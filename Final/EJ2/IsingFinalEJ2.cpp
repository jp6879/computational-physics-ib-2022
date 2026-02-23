#include <iostream>
#include <vector>
#include <list>
#include <assert.h>
#include <time.h>
#include <fstream>
#include <random>
#include <math.h>
#include <algorithm>
#include <string>
#include "ran2.h"
using namespace std;
std::int64_t seed = -1 * int64_t(abs(time(0)));

long long L = 100;
long long N = L * L;
long long NMCSteps = 10000;
double kb = 1, J = 1;

struct Red
{
    vector<vector<long long>> Red_Actual;
    double magnetizacionPS;
    double energiaPS;
    double Energia;
    double Mangnetizacion;

    Red()
    {
        Red_Actual.resize(L, vector<long long>(L));

        for (long long i = 0; i < L; i++)
            for (long long j = 0; j < L; j++)
                Red_Actual.at(i).at(j) = 1;

        Energia = EnergiaCalc();
        Mangnetizacion = MagnetizacionCalc();
        magnetizacionPS = MagnetizacionPSCalc();
        energiaPS = EnergiaPSCalc();
    }

    double vecindad(long long i, long long j)
    {
        return Red_Actual[(i + 1 + L) % L][(j + L) % L] + Red_Actual[(i - 1 + L) % L][(j + L) % L] +
               Red_Actual[(i + L) % L][(j - 1 + L) % L] + Red_Actual[(i + L) % L][(j + 1 + L) % L];
    }

    double MagnetizacionCalc()
    {
        Mangnetizacion = 0;
        for (long long i = 0; i < L; i++)
            for (long long j = 0; j < L; j++)
                Mangnetizacion += double(Red_Actual.at((i + L) % L).at((j + L) % L));

        return Mangnetizacion;
    }

    double EnergiaCalc()
    {
        Energia = 0;
        for (long long i = 0; i < L; i++)
            for (long long j = 0; j < L; j++)
                Energia += -(J / 2.0) * double(Red_Actual[(i + L) % L][(j + L) % L]) * vecindad(i, j);

        return Energia;
    }

    double EnergiaPSCalc()
    {
        return EnergiaCalc() / double(N);
    }

    double MagnetizacionPSCalc()
    {
        return MagnetizacionCalc() / double(N);
    }
};

Red Sistema;

void Montecarlo_Step(double temp)
{
    long long ri, rj;
    long long vec;
    double Ei, Ef, deltaE, p, w, M;

    ri = ran2(&seed) * (L + 1);
    rj = ran2(&seed) * (L + 1);

    vec = Sistema.vecindad(ri, rj);

    Ei = -J * vec * double(Sistema.Red_Actual.at((ri + L) % L).at((rj + L) % L));

    if (Sistema.Red_Actual.at((ri + L) % L).at((rj + L) % L) == -1)
    {
        Sistema.Red_Actual.at((ri + L) % L).at((rj + L) % L) = 1;
        Ef = -J * vec * double(Sistema.Red_Actual.at((ri + L) % L).at((rj + L) % L));
    }
    else
    {
        Sistema.Red_Actual.at((ri + L) % L).at((rj + L) % L) = -1;
        Ef = -J * vec * double(Sistema.Red_Actual.at((ri + L) % L).at((rj + L) % L));
    }

    deltaE = Ef - Ei;

    p = exp(-deltaE / (kb * temp));
    w = ran2(&seed);
    if (w <= p)
    {
    }
    else
    {
        if (Sistema.Red_Actual.at((ri + L) % L).at((rj + L) % L) == -1)
            Sistema.Red_Actual.at((ri + L) % L).at((rj + L) % L) = 1;
        else
            Sistema.Red_Actual.at((ri + L) % L).at((rj + L) % L) = -1;
    }
}

int main()
{
    for (double temp = 1.5; temp < 5; temp += 0.3)
    {
        fstream DatosEJ1;
        DatosEJ1.open("NDatosEj2_T-" + to_string(float(temp)) + "_L-10.txt", ios::out);
        DatosEJ1 << "NStep"
                 << "\t"
                 << "EnergiaPS"
                 << "\t"
                 << "MagnetizPS"
                 << "\n";
        for (long long n = 0; n <= NMCSteps * N; n++)
        {
            if (n % N == 0)
            {
                DatosEJ1 << n / N << "\t" << Sistema.EnergiaPSCalc() << "\t" << Sistema.MagnetizacionPSCalc() << "\n";
            }
            Montecarlo_Step(temp);
        }
    }

    return 0;
}
