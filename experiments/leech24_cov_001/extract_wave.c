/* Extract 24 verified-candidate columns via PLUQ on a little-endian host.
 * Build: cc -O2 extract_wave.c -lm4ri -o extract_wave
 * Run: ./extract_wave wave.bin > wave.lanes (one uint32 per representative).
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
    mzd_t *basis = mzd_kernel_left_pluq(matrix, 0);
    if (!basis || basis->ncols != 24 || basis->nrows != n) return 2;
    mzd_free(matrix);
    for (rci_t i = 0; i < n; ++i) {
        uint32_t lane = 0;
        for (rci_t k = 0; k < basis->ncols; ++k)
            lane |= ((uint32_t)mzd_read_bit(basis, i, k)) << k;
        if (fwrite(&lane, sizeof(lane), 1, stdout) != 1) return 3;
    }
    mzd_free(basis);
    return 0;
}
