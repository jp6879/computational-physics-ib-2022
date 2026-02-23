#include <iostream>
#include <vector>
#include <list>
#include <assert.h>
#include <time.h>
#include <fstream>
#include <random>
#include <math.h>
#include <algorithm>
#include "ran2.h"
using namespace std;
std::int64_t seed = -1 * int64_t(abs(time(0)));

int L = 15;
int N = L * L;
int NMCSteps = 1000000;
double kb = 1, J = 1;
double temp = 2.1;

struct Red
{
    vector<vector<int>> Red_Actual;
    double magnetizacionPS;
    double energiaPS;
    double Energia;
    double Mangnetizacion;

    Red()
    {
        Red_Actual.resize(L, vector<int>(L));

        for (int i = 0; i < L; i++)
            for (int j = 0; j < L; j++)
                Red_Actual.at(i).at(j) = 1;

        Energia = EnergiaCalc();
        Mangnetizacion = MagnetizacionCalc();
        magnetizacionPS = MagnetizacionPSCalc();
        energiaPS = EnergiaPSCalc();
    }

    double vecindad(int i, int j)
    {
        return Red_Actual[(i + 1 + L) % L][(j + L) % L] + Red_Actual[(i - 1 + L) % L][(j + L) % L] +
               Red_Actual[(i + L) % L][(j - 1 + L) % L] + Red_Actual[(i + L) % L][(j + 1 + L) % L];
    }

    double MagnetizacionCalc()
    {
        Mangnetizacion = 0;
        for (int i = 0; i < L; i++)
            for (int j = 0; j < L; j++)
                Mangnetizacion += double(Red_Actual.at((i + L) % L).at((j + L) % L));

        return Mangnetizacion;
    }

    double EnergiaCalc()
    {
        Energia = 0;
        for (int i = 0; i < L; i++)
            for (int j = 0; j < L; j++)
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

struct BC
{
    vector<double> BoltzmannCases;
    BC()
    {
        BoltzmannCases.resize(9);
        for (double i = 1; i < 9; i++)
        {
            BoltzmannCases.at(i) = exp(-i / (kb * temp));
        }
    }
};

BC ExpListos;

double Boltzmann(double DeltaE)
{
    return ExpListos.BoltzmannCases.at(DeltaE);
}

Red Sistema;

void Montecarlo_Step()
{
    int ri, rj;
    int vec;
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

    if (deltaE <= 0)
    {
    }
    else
    {
        p = Boltzmann(deltaE);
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
}

int main()
{
    fstream DatosEJ1;
    DatosEJ1.open("DatosEj6-T-2,1-L-15.txt", ios::out);
    DatosEJ1 << "NStep"
             << "\t"
             << "EnergiaPS"
             << "\t"
             << "MagnetizPS"
             << "\n";
    for (int n = 0; n <= NMCSteps * N; n++)
    {
        if (n % N == 0 && n > 1000*N)
        {
            DatosEJ1 << n / N << "\t" << Sistema.EnergiaPSCalc() << "\t" << Sistema.MagnetizacionPSCalc() << "\n";
        }
        Montecarlo_Step();
    }

    return 0;
}