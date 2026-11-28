#include "go2_control_cpp/readkey.hpp"

char readkey() {
    struct termios oldt, newt;
    tcgetattr(STDIN_FILENO, &oldt); // Save old settings
    newt = oldt;
    newt.c_lflag &= ~(ICANON | ECHO); // Disable canonical mode and echo
    tcsetattr(STDIN_FILENO, TCSANOW, &newt); // Apply new settings
    char c = getchar(); // Read one character
    tcsetattr(STDIN_FILENO, TCSANOW, &oldt); // Restore old settings
    return c;
}