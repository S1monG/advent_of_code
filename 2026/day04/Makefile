.DEFAULT_GOAL := run

.PHONY: build run clean

build: main

main: main.c
	$(CC) $(CFLAGS) -o $@ $<

run: build
	./main

clean:
	rm -f main