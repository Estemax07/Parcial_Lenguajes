#include <stdio.h>
#include <stdlib.h>

long long mcd(long long a, long long b) {
    if (b == 0) {
        return a;
    }
    return mcd(b, a % b);
}

int main(int argc, char *argv[]) {
    if (argc != 3) {
        fprintf(stderr, "Uso: %s a b\n", argv[0]);
        return 1;
    }

    long long a = atoll(argv[1]);
    long long b = atoll(argv[2]);

    printf("%lld\n", mcd(a, b));
    return 0;
}
