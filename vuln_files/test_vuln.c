#include <stdio.h>
#include <string.h>
#include <stdlib.h>

void vulnerable_function(char *userInput) {
    char buffer[64];

    // ❌ Critical Buffer Overflow Risk
    strcpy(buffer, userInput);

    // ❌ Dangerous User Input Capture
    gets(buffer);

    // ❌ Remote Code Execution Vector
    system(userInput);
}
