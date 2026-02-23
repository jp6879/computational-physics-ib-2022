#include <iostream>
#include <vector>
#include <list>
#include <assert.h>
#include <time.h>
#include <fstream>
#include <random>
using namespace std;


#define IM1 2147483563
#define IM2 2147483399
#define AM (1.0/IM1)
#define IMM1 (IM1-1)
#define IA1 40014
#define IA2 40692
#define IQ1 53668
#define IQ2 52774
#define IR1 12211
#define IR2 3791
#define NTAB 32
#define NDIV (1+IMM1/NTAB)
#define EPS 1.2e-7
#define RNMX (1.0-EPS)

const int L = 1024;
int Red[L][L] = {0};


//Call with idum a negative integer to initialize
float RAN2(long idum)
{   int j;
    long k;
    static long idum2=123456789;
    static long iy=0;
    static long iv[NTAB];
    float temp;
    if (idum <= 0) {
        if (-(idum) < 1) idum=1;
        else idum = -(idum);
        idum2=(idum);
        for (j=NTAB+7;j>=0;j--) {
            k=(idum)/IQ1;
            idum=IA1*(idum-k*IQ1)-k*IR1;
            if (idum < 0) idum += IM1;
            if (j < NTAB) iv[j] = idum;
        }
        iy=iv[0];
    }
    k=(idum)/IQ1;
    idum=IA1*(idum-k*IQ1)-k*IR1;
    if (idum < 0) idum += IM1;
    k=idum2/IQ2;
    idum2=IA2*(idum2-k*IQ2)-k*IR2;
    if (idum2 < 0) idum2 += IM2;
    j=iy/NDIV;
    iy=iv[j]-idum2;
    iv[j] = idum;
    if (iy < 1) iy += IMM1;
    if ((temp=AM*iy) > RNMX) return RNMX;
    else return temp;
};

//Camimantes
class Caminante
{
    public:
    bool moviendose = true;
    int tiempo_moviendo = 0;

    void Caminata(int x0,int y0)
    {   //Revisa la vecindad de Moore
        if(Red[((x0+1+L)%L)][((y0+L)%L)] == 255 || 
        Red[((x0-1+L)%L)][((y0+L)%L)] == 255 || 
        Red[((x0+L)%L)][((y0-1+L)%L)] == 255 || 
        Red[((x0+L)%L)][((y0+1+L)%L)] == 255 || 
        Red[((x0+1+L)%L)][((y0-1+L)%L)] == 255 || 
        Red[((x0+1+L)%L)][((y0+1+L)%L)] == 255 || 
        Red[((x0-1+L)%L)][((y0-1+L)%L)] == 255 || 
        Red[((x0-1+L)%L)][((y0+1+L)%L)] == 255)
        {
            Red[(x0+L)%L][(y0+L)%L] = 255;
            moviendose = false;
        }
        if(moviendose)
        {
            //Movimiento aleatorio
            int RD;
            RD = int(3*rand()/RAND_MAX);
            switch(RD)
            {
                case(0):
                    tiempo_moviendo++;
                    Caminata((x0-1+L)%L,(y0+L)%L);
                    break;
                case(1):
                    tiempo_moviendo++;
                    Caminata((x0+1+L)%L,(y0+L)%L);
                    break;
                case(2):
                    tiempo_moviendo++;
                    Caminata((x0+L)%L,(y0-1+L)%L);
                    break;
                case(3):
                    tiempo_moviendo++;
                    Caminata((x0+L)%L,(y0+1+L)%L);
                    break;
                default:
                    cout << "Error en RAN2" << endl;
                    break;
            };
        };
    };

};

int main(){
    //Semilla 

    Red[L/2][L/2] = 255;
    srand(time(0));
    int N_Caminantes = 20000;
    fstream datos_grilla;
    datos_grilla.open("Datos_Grilla.txt", ios::out);
    for (int i = 0; i < N_Caminantes; i++)
    {
        int x0 = rand()*L/RAND_MAX;
        int y0 = rand()*L/RAND_MAX;
        Caminante cm;
        while(cm.moviendose)
            cm.Caminata(x0,y0);
    }

    for(int i = 0; i < L ; i++)
    {
        for(int j = 0; j < L ; j++)
        {
            datos_grilla << Red[i][j];
            datos_grilla << " ";
        }
        datos_grilla << endl;
    }
    datos_grilla.close();
    
    return 0;
}




