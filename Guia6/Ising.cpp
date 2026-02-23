#include <iostream>
#include <vector>
#include <list>
#include <assert.h>
#include <time.h>
#include <fstream>
#include <random>
#include <math.h>
#include <algorithm>
using namespace std;

#define IM1 2147483563
#define IM2 2147483399
#define AM (1.0 / IM1)
#define IMM1 (IM1 - 1)
#define IA1 40014
#define IA2 40692
#define IQ1 53668
#define IQ2 52774
#define IR1 12211
#define IR2 3791
#define NTAB 32
#define NDIV (1 + IMM1 / NTAB)
#define EPS 1.2e-7
#define RNMX (1.0 - EPS)
float ran2(long *idum)
{
    int j;
    long k;
    static long idum2 = 123456789;
    static long iy = 0;
    static long iv[NTAB];
    float temp;
    if (*idum <= 0)
    { // Initialize.
        if (-(*idum) < 1)
            *idum = 1; // Be sure to prevent idum = 0.
        else
            *idum = -(*idum);
        idum2 = (*idum);
        for (j = NTAB + 7; j >= 0; j--)
        { // Load the shuffle table (after 8 warm-ups).
            k = (*idum) / IQ1;
            *idum = IA1 * (*idum - k * IQ1) - k * IR1;
            if (*idum < 0)
                *idum += IM1;
            if (j < NTAB)
                iv[j] = *idum;
        }
        iy = iv[0];
    }
    k = (*idum) / IQ1;                         // Start here when not initializing.
    *idum = IA1 * (*idum - k * IQ1) - k * IR1; // Compute idum=(IA1*idum) % IM1 without
    if (*idum < 0)
        *idum += IM1; // overflows by Schrage’s method.
    k = idum2 / IQ2;
    idum2 = IA2 * (idum2 - k * IQ2) - k * IR2; // Compute idum2=(IA2*idum) % IM2 likewise.
    if (idum2 < 0)
        idum2 += IM2;
    j = iy / NDIV;      // Will be in the range 0..NTAB-1.
    iy = iv[j] - idum2; // Here idum is shuffled, idum and idum2 are
    iv[j] = *idum;      // combined to generate output.
    if (iy < 1)
        iy += IMM1;
    if ((temp = AM * iy) > RNMX)
        return RNMX; // Because users don’t expect endpoint values.
    else
        return temp;
}

vector<vector<int>> Red;
int N = 32;

int vecindad(int i, int j)
{
    return Red[(i + 1 + N) % N][(j + N) % N] + Red[(i - 1 + N) % N][(j + N) % N] + Red[(i + N) % N][(j - 1 + N) % N] + Red[(i + N) % N][(j + 1 + N) % N];
};

float Boltzmann(float DeltaE, float k, float Temp)
{
    return exp(-DeltaE / (k * Temp));
}

int main()
{
    int J = 1, k = 1, t_max = 600;
    float M = 0, E = 0;
    float Temp = 5;
    float tiempo = 0;

    vector<float> tiempos(t_max, 0);
    vector<float> Energias(t_max, 0);
    vector<float> Magnetizaciones(t_max, 0);
    vector<int> zeros(N, 0);

    for (int i = 0; i < N; i++)
        Red.push_back(zeros);

    srand(time(0));
    long *idumx = new long();
    *idumx = -1 * long(abs(rand()));

    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++)
        {
            if (ran2(idumx) <= 0.5)
                Red[i][j] = 1;
            else
                Red[i][j] = -1;
        }

    for (int i = 0; i < N; i++)
    {
        for (int j = 0; j < N; j++)
        {
            E += -(float(J) / 2.0) * float(Red[(i + N) % N][(j + N) % N]) * float(vecindad(i, j));
            M += float(Red[(i + N) % N][(j + N) % N]) / float(N);
        }
    }

    cout << "Energía " << E << " Magnetizacion " << M << endl;

    fstream datos_red_inicial;
    datos_red_inicial.open("Datos_Red_Inicial_caliente.txt", ios::out);

    for (int i = 0; i < N; i++)
    {
        for (int j = 0; j < N; j++)
        {
            if (i == N - 1 && j == N - 1)
                datos_red_inicial << Red[i][j];
            else
                datos_red_inicial << Red[i][j] << ",";
        }
    }
    datos_red_inicial.close();

    int idx, idy;
    int Ei, Ef, DeltaE;
    float p, w, Mi, Mf, DeltaM;
    for (int t = 0; t < N * N * t_max; t++)
    {
        idx = ran2(idumx) * (N + 1);
        idy = ran2(idumx) * (N + 1);
        int vec = vecindad(idx, idy);
        Ei = -J * vec * Red[(idx + N) % N][(idy + N) % N];
        if (Red[(idx + N) % N][(idy + N) % N] == -1)
        {
            Red[(idx + N) % N][(idy + N) % N] = 1;
            Ef = -J * vec * Red[(idx + N) % N][(idy + N) % N];
        }
        else
        {
            Red[(idx + N) % N][(idy + N) % N] = -1;
            Ef = -J * vec * Red[(idx + N) % N][(idy + N) % N];
        }
        Mf = float(Red[(idx + N) % N][(idy + N) % N]) / float(N);
        DeltaE = Ef - Ei;
        p = Boltzmann(DeltaE, k, Temp);
        w = ran2(idumx);

        if (w <= p)
        {
            E += DeltaE;
            M += 2*Mf;
        }
        else
        {
            if (Red[(idx + N) % N][(idy + N) % N] == -1)
                Red[(idx + N) % N][(idy + N) % N] = 1;
            else
                Red[(idx + N) % N][(idy + N) % N] = -1;
        }

        if (t % N * N == 0)
        {
            tiempos[t / (N * N)] = t/(N*N);
            Energias[t / (N * N)] = E;
            Magnetizaciones[t / (N * N)] = M;
        }
    }

    cout << "Energia"
         << " " << E << " "
         << "Magnetizacion"
         << " " << M << endl;

    fstream datos_red, datos_tiempos, datos_energias, datos_magnet;
    datos_red.open("Datos_Red_caliente.txt", ios::out);
    datos_tiempos.open("Datos_tiempos_caliente.txt", ios::out);
    datos_energias.open("Datos_energias_caliente.txt", ios ::out);
    datos_magnet.open("Datos_magnetizacion_caliente.txt", ios::out);
    for (int i = 0; i < N; i++)
    {
        for (int j = 0; j < N; j++)
        {
            if (i == N - 1 && j == N - 1)
                datos_red << Red[i][j];
            else
                datos_red << Red[i][j] << ",";
        }
    }

    for (int t = 0; t < t_max; t++)
    {
        if (t != t_max - 1)
        {
            datos_tiempos << tiempos[t] << ",";
            datos_energias << Energias[t] << ",";
            datos_magnet << Magnetizaciones[t] << ",";
        }
        else
        {
            datos_tiempos << tiempos[t];
            datos_energias << Energias[t];
            datos_magnet << Magnetizaciones[t];
        }
    }
    datos_red.close();
    datos_tiempos.close();
    datos_energias.close();
    datos_magnet.close();
}
