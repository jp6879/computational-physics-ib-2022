#include <iostream>
#include <vector>
#include <list>
#include <assert.h>
#include <time.h>
#include <fstream>
#include <random>
#include "ran2.h"
using namespace std;

//Iinicialización de condiciones iniciales
int Nc = 30;
int Nmax = 2000;
int N = Nc * Nc;
int L = sqrt(N / 0.3) + 1;
std::int64_t seed = -1*int64_t(abs(time(0)));

//Estructura de cada átomo individual
struct atomos
{
    //Almaceno posicion, velocidad, fuerza y energías de cada partícula
    vector<double> X;
    vector<double> Y;
    vector<double> Px;
    vector<double> Py;
    vector<double> Fx0;
    vector<double> Fy0;
    vector<double> Fx1;
    vector<double> Fy1;
    vector<double> Ek;
    vector<double> Ep;

    atomos()
    {
        X.resize(Nmax);
        Y.resize(Nmax);
        Px.resize(Nmax);
        Py.resize(Nmax);
        Fx0.resize(Nmax);
        Fy0.resize(Nmax);
        Fx1.resize(Nmax);
        Fy1.resize(Nmax);
        Ek.resize(Nmax);
        Ep.resize(Nmax);
    }

    //Devuelve la distancia entre dos átmos
    double distance(const atomos &aj, int t)
    {
        return sqrt((X[t] - aj.X[t]) * (X[t] - aj.X[t]) + (Y[t] - aj.Y[t]) * (Y[t] - aj.Y[t]));
    }
};

//Random unos para la velocidad inicial
int randomunos()
{
    if (ran2(&seed) >= 0.5)
        return 1;
    else
        return -1;
};

//Modulo de la fuerza
double ModFr(double rn)
{
    double rnst = rn * rn * rn * rn * rn * rn * rn;
    double rntr = rnst * rn * rn * rn * rn * rn * rn;

    return (48.0 / rntr) - (24.0 / rnst);
};

//Sistema a considerar
vector<atomos> Sistema;

//Calculo fuerza en dirección x
double Fx(int i, int t)
{
    double result = 0;
    for (int j = 0; j < N; j++)
    {
        if (i != j)
        {
            result += ((Sistema[i].X[t] - Sistema[j].X[t]) / (Sistema[i].distance(Sistema[j], t))) * ModFr(Sistema[i].distance(Sistema[j], t));
        }
    }

    return result;
}

//Calculo fuerza en dirección y
double Fy(int i, int t)
{
    double result = 0;
    for (int j = 0; j < N; j++)
    {
        if (i != j)
        {
            result += ((Sistema[i].Y[t] - Sistema[j].Y[t]) / (Sistema[i].distance(Sistema[j], t))) * ModFr(Sistema[i].distance(Sistema[j], t));
        }
    }

    return result;
}

//Potencial L-J para las energías potenciales
double PotLJ(double rn)
{
    double rns = rn * rn * rn * rn * rn * rn;
    double rntw = rns * rn * rn * rn * rn * rn * rn;
    return 4.0 * (1.0 / (rntw)-1.0 / (rns));
}

//Calculo del potencial
double PotCalc(int i, int t)
{
    double result = 0;
    for (int j = 0; j < N; j++)
    {
        if (i != j)
        {
            result += PotLJ(Sistema[i].distance(Sistema[j], t));
        }
    }

    return result;
}

//Choques contra las paredes
void Choque(int i, int t)
{
    if (Sistema[i].Y[t] >= L)
    {
        Sistema[i].Y[t] = Sistema[i].Y[t];
        Sistema[i].Px[t] *= -1;
        Sistema[i].Py[t] *= -1;
    }
    if (Sistema[i].X[t] >= L)
    {
        Sistema[i].X[t] = Sistema[i].X[t];
        Sistema[i].Px[t] *= -1;
        Sistema[i].Py[t] *= -1;
    }
    if (Sistema[i].X[t] <= 0)
    {
        Sistema[i].X[t] = Sistema[i].X[t];
        Sistema[i].Px[t] *= -1;
        Sistema[i].Py[t] *= -1;
    }
    if (Sistema[i].Y[t] <= 0)
    {
        Sistema[i].Y[t] = Sistema[i].Y[t];
        Sistema[i].Px[t] *= -1;
        Sistema[i].Py[t] *= -1;
    }
}


int main()
{
    //Paso de tiempo y velocidad inicial
    double h = 0.005, v0 = 1.1;
    Sistema.resize(N);
    float a = float(L) / (Nc + 1);
    //Llenado de las velocidades del sistema a tiempo 0
    for (int n = 0; n < Nc; n++)
    {
        for (int j = 0; j < Nc; j++)
        {
            Sistema[n * Nc + j].X[0] = (j + 1) * a;
            Sistema[n * Nc + j].Y[0] = (n + 1) * a;
            Sistema[n * Nc + j].Px[0] = v0 * randomunos();
        }
    
    }
    //Variables para utilizar en Verlet
    double Fx0, Fx1, Fy0, Fy1;

    //Energía a tiempo 0
    for (int i = 0; i < N; i++)
    {
        Sistema[i].Ek[0] = 0.5 * (Sistema[i].Px[0] * Sistema[i].Px[0] + Sistema[i].Py[0] * Sistema[i].Py[0]);
        Sistema[i].Ep[0] = PotCalc(i, 0);
    }
    
    //Inicio de algoritmo de Verlet
    for (int t = 0; t < Nmax - 1; t++)
    {
        for (int i = 0; i < N; i++)
        {
            Sistema[i].Fx0[t] = Fx(i, t);
            Sistema[i].Fy0[t] = Fy(i, t);
        }
        for (int i = 0; i < N; i++)
        {
            Sistema[i].X[t + 1] = Sistema[i].X[t] + Sistema[i].Px[t] * h + 0.5 * Sistema[i].Fx0[t] * h * h;
            Sistema[i].Y[t + 1] = Sistema[i].Y[t] + Sistema[i].Py[t] * h + 0.5 * Sistema[i].Fy0[t] * h * h;
        }
        for (int i = 0; i < N; i++)
        {
            Sistema[i].Fx1[t] = Fx(i, t + 1);
            Sistema[i].Fy1[t] = Fy(i, t + 1);
        }
        for (int i = 0; i < N; i++)
        {
            Sistema[i].Px[t + 1] = Sistema[i].Px[t] + 0.5 * h * (Sistema[i].Fx1[t] + Sistema[i].Fx0[t]);
            Sistema[i].Py[t + 1] = Sistema[i].Py[t] + 0.5 * h * (Sistema[i].Fy1[t] + Sistema[i].Fy0[t]);
            Choque(i, t + 1);
            Sistema[i].Ek[t+1] = 0.5 * (Sistema[i].Px[t+1] * Sistema[i].Px[t+1] + Sistema[i].Py[t+1] * Sistema[i].Py[t+1]);
            Sistema[i].Ep[t+1] = PotCalc(i, t+1);
        }
        cout << t << endl;
    }

    //Almacenamiento de datos
    fstream DatosTotal, DatosEnergias;

    DatosTotal.open("DatosEj3.txt", ios::out);
    DatosEnergias.open("DatosEj3Energias.txt", ios::out);
    DatosTotal << "N_Atomo"
               << "\t"
               << "Tiempo"
               << "\t"
               << "Posicionx"
               << "\t"
               << "Posiciony"
               << "\t"
               << "Momentox"
               << "\t"
               << "Momentoy"
               << "\n";
    DatosEnergias << "Ek"
                  << "\t"
                  << "Ep"
                  << "\n";

    for (int i = 0; i < N; i++)
    {
        for (int t = 0; t < Nmax; t++)
        {
            DatosTotal << i << "\t" << t * h << "\t" << Sistema[i].X[t] << "\t" << Sistema[i].Y[t] << "\t"
                       << Sistema[i].Px[t] << "\t" << Sistema[i].Py[t] << "\n";
        }
    }
    DatosTotal.close();

    double EkAux = 0, EpAux = 0;

    for (int t = 0; t < Nmax; t++)
    {
        for (int i = 0; i < N; i++)
        {
            EkAux += Sistema[i].Ek[t];
            EpAux += Sistema[i].Ep[t];
        }
        EpAux /= 2.0;
        DatosEnergias << EkAux << "\t" << EpAux << "\n";
        EkAux = 0;
        EpAux = 0;
    }
    DatosEnergias.close();
}