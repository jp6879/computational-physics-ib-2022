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
    int numero = 0;
    for (float x0 = -1.8; x0 <= 1.8; x0 += 0.36)
    {
        float v0, F0, F1, w, F;
        F = 0;
        w = 0;
        float h = 0.01;
        int tmax = 35;
        int N = tmax / h;

        vector<float> X(N, 0);
        vector<float> V(N, 0);
        vector<float> T(N, 0);
        v0 = 0;

        X[0] = x0;
        V[0] = v0;

        fstream datosE2;
        datosE2.open("datosE2ii_x0=" + to_string(numero) + ".txt", ios::out);
        numero++;
        for (int n = 0; n < N - 1; n++)
        {
            T[n] = n * h;
            F0 = X[n] * 0.5 - pow(X[n], 3) * 0.5 + F * cos(w * n * h);
            X[n + 1] = X[n] + V[n] * h + 0.5 * F0 * h * h;
            F1 = X[n + 1] * 0.5 - pow(X[n + 1], 3) * 0.5 + F * cos(w * (n + 1) * h);
            V[n + 1] = V[n] + h * 0.5 * (F1 + F0);
        }
        T[N - 1] = N * h;
        datosE2 << "Tiempo"
                << "\t"
                << "Posicion"
                << "\t"
                << "Velocidad"
                << "\n";
        for (int i = 0; i < N; i++)
            datosE2 << T[i] << "\t" << X[i] << "\t" << V[i] << "\n";
    }
}