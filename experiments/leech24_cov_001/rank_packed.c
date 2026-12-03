/* Exact rank of the collective_star.py output on little-endian hosts.
 * Build: cc -O2 rank_packed.c -lm4ri -o rank_packed
 */
#include <m4ri/m4ri.h>
#include <stdint.h>
#include <stdio.h>

int main(int argc, char **argv) {
    const rci_t n = 98280;
    const uint16_t one = 1;
    if (argc != 2 || *(const unsigned char *)&one != 1 || sizeof(word) != 8) {
        fprintf(stderr, "Usage: rank_packed wave.bin (little-endian, 64-bit M4RI words)\n");
        return 1;
    }
    FILE *file = fopen(argv[1], "rb");
    if (!file) {
        perror(argv[1]);
        return 1;
    }
    mzd_t *matrix = mzd_init(n, n);
    for (rci_t i = 0; i < n; ++i) {
        if (fread(mzd_row(matrix, i), 1, n / 8, file) != (size_t)n / 8) {
            fprintf(stderr, "Incomplete matrix at row %d\n", i);
            return 1;
        }
    }
    if (fgetc(file) != EOF || ferror(file)) {
        fprintf(stderr, "Unexpected data after matrix or read error\n");
        return 1;
    }
    fclose(file);
    rci_t rank = mzd_echelonize(matrix, 0);
    printf("rank %d, nullity %d\n", rank, n - rank);
    mzd_free(matrix);
    return 0;
}
