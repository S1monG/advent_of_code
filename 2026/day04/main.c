#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_LINE_LENGTH 16

static int
equal_positions(const char line[], int sl, int size)
{
  char seq[size];  // sequence
  int i;
  int end = 0;

  // Populate seq with '?' to begin with
  for (i = 0; i < size; ++i) {
    seq[i] = '?';
  }

  while (end < strlen(line)) {
    int sp = end % sl;  // sequence position
    const char c = line[end];
    if (c != '?') {
      if (seq[sp] != '?' && seq[sp] != c) {
        return 0;
      }
      seq[sp] = c;
    }
    end++;
  }

  return 1;
}

static int
solve_line(const char line[], int size)
{
  int sl; // sequence length
  int ll = strlen(line); // line length

  for (sl = 1; sl < ll; ++sl) {
    if (equal_positions(line, sl, size)) {
      return sl;
    }
  }
  return ll;
}

int
main(void)
{
  FILE *input_file;
  char line[MAX_LINE_LENGTH];
  const char *fname = "input.txt";
  int is_1 = 0;  // number of instructions
  int is_2 = 0;
  char *big_line; // for part 2

  input_file = fopen(fname, "r");
  while (fgets(line, sizeof line, input_file) != NULL) { // read until new line
    line[strcspn(line, "\n")] = '\0'; // remove trailing newline character
    is_1 += solve_line(line, MAX_LINE_LENGTH);
  }
  fclose(input_file);


  input_file = fopen(fname, "r");
  big_line = malloc(500); // whatever start with 500 bytes
  int total_pointer_size = 500;
  int total_string_size = 0;

  while (fgets(line, sizeof line, input_file) != NULL) { // read until new line
    line[strcspn(line, "\n")] = '\0'; // remove trailing newline character
    int ss = strlen(line);

    if (total_string_size + ss + 1 > total_pointer_size) {
      char *tmp = realloc(big_line, total_pointer_size * 2);
      if (!tmp) {
        free(big_line);
        return 1;
      }
      total_pointer_size *= 2;
      big_line = tmp;

    }

    memcpy(&big_line[total_string_size], line, ss+1);
    total_string_size += ss;
  }
  is_2 = solve_line(big_line, total_string_size / 2);
  fclose(input_file);
  free(big_line);

  printf("Part 1: %i\n", is_1);
  printf("Part 2: %i\n", is_2);

  return 0;
}