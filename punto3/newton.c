#include <stdio.h>

double mi_sqrt(double x) {
    if (x < 0) {
        return -1.0;
    }

    if (x == 0) {
        return 0.0;
    }

    double actual = x;
    double anterior = 0.0;
    double eps = 0.0000000001;

    while ((actual - anterior > eps) || (anterior - actual > eps)) {
        anterior = actual;
        actual = 0.5 * (actual + x / actual);
    }

    return actual;
}
