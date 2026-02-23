#include <iostream>
#include <vector>
#include <list>
#include <assert.h>
#include <time.h>
#include <fstream>
#include <random>
using namespace std;
// g++ -O3 -o dla dla.cpp
//  RAN2 implementation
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
	k = (*idum) / IQ1;						   // Start here when not initializing.
	*idum = IA1 * (*idum - k * IQ1) - k * IR1; // Compute idum=(IA1*idum) % IM1 without
	if (*idum < 0)
		*idum += IM1; // overflows by Schrage’s method.
	k = idum2 / IQ2;
	idum2 = IA2 * (idum2 - k * IQ2) - k * IR2; // Compute idum2=(IA2*idum) % IM2 likewise.
	if (idum2 < 0)
		idum2 += IM2;
	j = iy / NDIV;		// Will be in the range 0..NTAB-1.
	iy = iv[j] - idum2; // Here idum is shuffled, idum and idum2 are
	iv[j] = *idum;		// combined to generate output.
	if (iy < 1)
		iy += IMM1;
	if ((temp = AM * iy) > RNMX)
		return RNMX; // Because users don’t expect endpoint values.
	else
		return temp;
}

const int L = 1024;
vector<vector<int>> Red;
class Caminante
{
public:
	// Posicion del caminante y tiempo moviendose
	int x, y, tiempo_moviendo;
	bool moviendose;
	long *idumt = new long();

	// Inicialzacion de las condiciones iniciales
	Caminante(int x0, int y0)
	{
		x = x0;
		y = y0;
		tiempo_moviendo = 0;
		moviendose = true;
		*idumt = -1 * long(abs(rand()));
	}
	// Método para chequear si no se pegó
	void Chequear_Vecindario()
	{
		// Revisa la vecindad de Moore
		if (Red[((x + 1 + L) % L)][((y + L) % L)] != 0 ||
			Red[((x - 1 + L) % L)][((y + L) % L)] != 0 ||
			Red[((x + L) % L)][((y - 1 + L) % L)] != 0 ||
			Red[((x + L) % L)][((y + 1 + L) % L)] != 0 ||
			Red[((x + 1 + L) % L)][((y - 1 + L) % L)] != 0 ||
			Red[((x + 1 + L) % L)][((y + 1 + L) % L)] != 0 ||
			Red[((x - 1 + L) % L)][((y - 1 + L) % L)] != 0 ||
			Red[((x - 1 + L) % L)][((y + 1 + L) % L)] != 0)
		{
			// Queda pegado y deja de moverse
			Red[(x + L) % L][(y + L) % L] = tiempo_moviendo;
			moviendose = false;
		}
	}

	void Paso_Aleatorio()
	{
		int RD;
		RD = int((3 + 1) * ran2(idumt));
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
	for (int Ensemble = 0; Ensemble < 10; Ensemble++)
	{
		Red.clear();
		//Cantidad de partículas
		int N_Caminantes = 20000;
		bool No_Final = true;
		srand(time(0));
		//Inicializacion de la red y la semilla
		vector<int> zeros(L, 0);
		for (int i = 0; i < L; i++)
			Red.push_back(zeros);
		Red[L / 2][L / 2] = 1;

		long *idumx = new long();
		*idumx = -1 * long(abs(rand()));

		//Partículas en posiciones aleatorias
		std::vector<Caminante> Total;
		for (int i = 0; i < N_Caminantes; i++)
			Total.push_back(Caminante(int((L + 1) * ran2(idumx)), int((L + 1) * ran2(idumx))));

		//Loop de movimientos
		while (No_Final)
		{
			for (int i = 0; i < Total.size(); i++)
			{	//Si se mueve chequea si sigue o para
				if (Total[i].moviendose)
				{
					Total[i].Chequear_Vecindario();
					Total[i].Paso_Aleatorio();
				}
			};
			//Cantidad de particulas moviendose en este paso de tiempo
			int SumMov = 0;
			for (int i = 0; i < Total.size(); i++)
			{

				if (Total[i].moviendose == true)
					SumMov++;
			};
			//Una vez que se pega el 95% termina
			if (SumMov == 1000)
				No_Final = false;
			//Contador de cuantas se van pegando cada 1000
			if (SumMov % 1000 == 0)
				cout << SumMov << endl;
		}

		fstream datos_grilla_crudos, datos_caminantes;

		datos_grilla_crudos.open("Datos_Grilla_Crudos__" + to_string(Ensemble) + ".txt", ios::out);
		datos_caminantes.open("Datos_Caminantes__" + to_string(Ensemble) + ".txt",ios::out);

		for (int i = 0; i < N_Caminantes; i++)
		{
			if (i == N_Caminantes - 1)
			{
				datos_caminantes << Total.at(i).tiempo_moviendo;
			}
			else
			{
				datos_caminantes << Total.at(i).tiempo_moviendo << ',';
			}
		}

		for (int i = 0; i < L; i++)
		{
			for (int j = 0; j < L; j++)
			{
				if (i == L - 1 && j == L - 1)
				{
					datos_grilla_crudos << Red[i][j];
				}
				else
				{
					datos_grilla_crudos << Red[i][j] << ',';
				}
			}
		}
		datos_caminantes.close();
		datos_grilla_crudos.close();
	}
}