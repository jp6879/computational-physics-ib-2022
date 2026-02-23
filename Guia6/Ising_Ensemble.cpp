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
int N_Ensemble = 100;
struct Mediciones
{
    float Temperatura;
    vector<int> Energias_;
    vector<float> Magnetizaciones_;
};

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
    int J = 1, k = 1, t_max = 1000;
    vector<int> zeros(N, 0);
    srand(time(0));
    vector<Mediciones> Datos;
    Datos.resize(35);
    for (int i = 0; i < 35; i++)
    {
        for (int j = 0; j < N_Ensemble; j++)
        {
            Datos[i].Energias_.push_back(0);
            Datos[i].Magnetizaciones_.push_back(0);
            Datos[i].Temperatura = 0;
        }
    }

    int n_temps = 0;

    for (float Temp = 3; Temp >= 1.3; Temp -= 0.05)
    {
        vector<float> Magnetizaciones(N_Ensemble, 0);
        vector<int> Energias(N_Ensemble, 0);
        for (int Ensemble = 0; Ensemble < N_Ensemble; Ensemble++)
        {
            float M = 0, E = 0;
            float tiempo = 0;

            Red.clear();

            for (int i = 0; i < N; i++)
                Red.push_back(zeros);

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
                    M += float(Red[(i + N) % N][(j + N) % N]);
                }
            }

            int idx, idy;
            int Ei, Ef, DeltaE;
            float p, w, Mf;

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

                Mf = float(Red[(idx + N) % N][(idy + N) % N]);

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
            }
            Magnetizaciones[Ensemble] = M;
            Energias[Ensemble] = E;
        }

        Datos[n_temps].Energias_ = Energias;
        Datos[n_temps].Magnetizaciones_ = Magnetizaciones;
        Datos[n_temps].Temperatura = Temp;
        n_temps++;
        cout << n_temps << endl;
    }

    fstream datos_temp, datos_energ, datos_magnet;

    datos_temp.open("Ens_Temperatura.txt", ios::out);
    datos_energ.open("Ens_Energias.txt", ios::out);
    datos_magnet.open("Ens_Magnets.txt", ios::out);

    for (int i = 0; i < n_temps; i++)
    {
        if (i == n_temps - 1)
        {
            datos_temp << Datos[i].Temperatura;
        }
        else
        {
            datos_temp << Datos[i].Temperatura << " ";
        }
        for (int j = 0; j < N_Ensemble; j++)
        {
            if (j == N_Ensemble - 1)
            {
                datos_energ << Datos[i].Energias_[j];
                datos_magnet << Datos[i].Magnetizaciones_[j];
            }
            else
            {
                datos_energ << Datos[i].Energias_[j] << " ";
                datos_magnet << Datos[i].Magnetizaciones_[j] << " ";
            }
        }
        datos_temp << "\n";
        datos_energ << "\n";
        datos_magnet << "\n";
    }

    datos_temp.close();
    datos_energ.close();
    datos_magnet.close();
}
