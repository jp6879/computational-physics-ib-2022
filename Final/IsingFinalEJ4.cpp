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

int L = 10;
int N = L * L;
int NMCSteps = 10000;
double kb = 1, J = 1;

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
    BC(double temp)
    {
        BoltzmannCases.resize(9);
        for (double i = 1; i < 9; i++)
        {
            BoltzmannCases.at(i) = exp(-i / (kb * temp));
        }
    }
};

double Boltzmann(double DeltaE,BC ExpListos)
{
    return ExpListos.BoltzmannCases.at(DeltaE);
}

void Montecarlo_Step(double temp,BC ExpListos,Red &Sistema)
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
        p = Boltzmann(deltaE,ExpListos);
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
    fstream DatosEJ3;
    DatosEJ3.open("DatosEj5_L-10.txt", ios::out);
    DatosEJ3 << "NStep"
             << "\t"
             << "Energia"
             << "\t"
             << "Magnetiz"
             << "\t"
             << "Temperatura"
             << "\n";
    for (double temp = 2.5; temp >= 2.1; temp -= 0.0025)
    {
        Red Sistema;
        BC ExpListos(temp);
        for (int n = 0; n <= NMCSteps * N; n++)
        {
            if (n == NMCSteps * N && n % N == 0 && n > 30*N)
            {
                DatosEJ3 << n / N << "\t" << Sistema.EnergiaCalc() << "\t" << Sistema.MagnetizacionCalc() << "\t" << temp << "\n";
            }
            else if (n % N == 0 && n > 30*N)
            {
                DatosEJ3 << n / N << "\t" << Sistema.EnergiaCalc() << "\t" << Sistema.MagnetizacionCalc() << "\t" << temp << "\n";
            }
            Montecarlo_Step(temp,ExpListos,Sistema);
        }
        cout << temp << endl;
    }
    return 0;
}
