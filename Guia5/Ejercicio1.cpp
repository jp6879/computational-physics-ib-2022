#include <iostream>
#include <vector>
#include <list>
#include <assert.h>
#include <time.h>
#include <fstream>
#include <random>
using namespace std;

const int L = 1024;
vector<vector<int>> Red;
class Caminante
{
public:
	// Posicion del caminante y tiempo moviendose
	int x, y, tiempo_moviendo;
	bool moviendose;
	// Inicialzacion de las condiciones iniciales
	Caminante(int x0, int y0)
	{
		x = x0;
		y = y0;
		tiempo_moviendo = 0;
		moviendose = true;
	}
	// Método para chequear si no se pegó
	void Chequear_Vecindario()
	{
		// Revisa la vecindad de Moore
		if (Red[((x + 1 + L) % L)][((y + L) % L)] == 255 ||
			Red[((x - 1 + L) % L)][((y + L) % L)] == 255 ||
			Red[((x + L) % L)][((y - 1 + L) % L)] == 255 ||
			Red[((x + L) % L)][((y + 1 + L) % L)] == 255 ||
			Red[((x + 1 + L) % L)][((y - 1 + L) % L)] == 255 ||
			Red[((x + 1 + L) % L)][((y + 1 + L) % L)] == 255 ||
			Red[((x - 1 + L) % L)][((y - 1 + L) % L)] == 255 ||
			Red[((x - 1 + L) % L)][((y + 1 + L) % L)] == 255)
		{
			// Queda pegado y deja de moverse
			Red[(x + L) % L][(y + L) % L] = 255;
			moviendose = false;
		}
	}

	void Paso_Aleatorio()
	{
		int RD;
		RD = int(3 * rand() / RAND_MAX);
		switch (RD)
		{
		case (0):
			tiempo_moviendo++;
			x = (x - 1 + L) % L;
			y = (y + L) % L;
			break;
		case (1):
			tiempo_moviendo++;
			x = (x + 1 + L) % L;
			y = (y + L) % L;
			break;
		case (2):
			tiempo_moviendo++;
			x = (x + L) % L;
			y = (y - 1 + L) % L;
			break;
		case (3):
			tiempo_moviendo++;
			x = (x + L) % L;
			y = (y + 1 + L) % L;
			break;
		default:
			cout << "Error en RAN2" << endl;
			break;
		}
	};
};

int main()
{
	int N_Caminantes = 20000;
	bool No_Final = true;
	srand(time(0));
	vector<int> zeros(L, 0);
	for (int i = 0; i < L; i++)
		Red.push_back(zeros);

	Red[L / 2][L / 2] = 255;

	std::vector<Caminante> Total;
	for (int i = 0; i < N_Caminantes; i++)
		Total.push_back(Caminante(int(L * rand() / RAND_MAX), int(L * rand() / RAND_MAX)));

	while (No_Final)
	{
		for (int i = 0; i < Total.size(); i++)
		{
			if (Total[i].moviendose)
			{
				Total[i].Chequear_Vecindario();
				Total[i].Paso_Aleatorio();
			}
		};
		
		int SumMov = 0;
		for (int i = 0; i < Total.size(); i++)
		{
			
			if (Total[i].moviendose == true)
				SumMov++;
		};
		if (SumMov == 0)
			No_Final = false;
	}

	fstream datos_grilla;
	datos_grilla.open("Datos_Grilla.txt", ios::out);

	for (int i = 0; i < L; i++)
	{
		for (int j = 0; j < L; j++)
		{
			datos_grilla << Red[i][j];
		}
		datos_grilla << endl;
	}
	datos_grilla.close();
}