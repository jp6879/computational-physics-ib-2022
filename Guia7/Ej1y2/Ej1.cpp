#include <iostream>
#include <vector>
#include <list>
#include <assert.h>
#include <time.h>
#include <fstream>
#include <random>
using namespace std;

int main()
{
    double x0 = 1, p0 = 1, k = 0.1, h = 0.00001, a0, a1;
    int tmax = 31;
    int N = tmax / h;
    vector<double> X(N, 0);
    vector<double> P(N, 0);
    vector<double> E(N, 0);
    X[0] = x0;
    P[0] = p0;
    fstream datos_posicion, datos_momentos, datos_energia, datos_tiempo;

    datos_posicion.open("datos_posicion.txt", ios::out);
    datos_momentos.open("datos_momentos.txt", ios::out);
    datos_energia.open("datos_energia.txt", ios::out);
    datos_tiempo.open("datos_tiempo.txt", ios::out);

    for (int i = 0; i < N - 1; i++)
    {
        datos_tiempo << i * h << ",";
        a0 = -k * X[i];
        X[i + 1] = X[i] + P[i] * h + 0.5 * a0 * h*h;
        a1 = -k * X[i + 1];
        P[i + 1] = P[i] + 0.5 * h * (a1 + a0);
        E[i] = P[i]*P[i] * 0.5 + X[i]*X[i] * 0.5;
    }
    E[N - 1] = P[N - 1] * P[N - 1] * 0.5 + X[N - 1] * X[N - 1] * 0.5;
    datos_tiempo << N * h;
    for (int i = 0; i < X.size(); i++)
    {
        if (i == X.size() - 1)
        {
            datos_posicion << X[i];
        }
        else
        {
            datos_posicion << X[i] << ",";
        }
    }

    for (int j = 0; j < P.size(); j++)
    {
        if (j == P.size() - 1)
        {
            datos_momentos << P[j];
        }
        else
        {
            datos_momentos << P[j] << ",";
        }
    }

    for (int i = 0; i < E.size(); i++)
    {
        if (i == E.size() - 1)
        {
            datos_energia << E[i];
        }
        else
        {
            datos_energia << E[i] << ",";
        }
    }

    datos_momentos.close();
    datos_posicion.close();
    datos_energia.close();
    return 0;
}