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

int main()
{
    for (int i = 0 ; i < 100; i++)
    {
        cout << int(ran2(&seed)*11) << " ";
    }
}
