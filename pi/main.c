// arm_receiver.c  — runs on the Pi B+
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <sys/socket.h>
#include <netinet/in.h>

void handleCommand(const char* cmd) 
{
    // This placeholder, replace
    if      (strcmp(cmd, "GRIP_OPEN")  == 0) printf("→ Gripper open\n");
    else if (strcmp(cmd, "GRIP_CLOSE") == 0) printf("→ Gripper close\n");
    else if (strcmp(cmd, "ELBOW_UP")   == 0) printf("→ Elbow up\n");
    else if (strcmp(cmd, "ELBOW_DOWN") == 0) printf("→ Elbow down\n");
    else if (strcmp(cmd, "BASE_LEFT")  == 0) printf("→ Base left\n");
    else if (strcmp(cmd, "BASE_RIGHT") == 0) printf("→ Base right\n");
}

int main(int argc, char **argv) 
{
    int PORT = 5000;

    for(size_t i = 0; i < argc; i++)
    {
        if(strcmp(argv[i], "-p") == 0 && i + 1 < argc)
            PORT = atoi(argv[++i]);
    }

    int sock = socket(AF_INET, SOCK_DGRAM, 0);

    struct sockaddr_in addr = {0};
    addr.sin_family = AF_INET;
    addr.sin_port = htons(PORT);
    addr.sin_addr.s_addr = INADDR_ANY;

    bind(sock, (struct sockaddr*)&addr, sizeof(addr));
    printf("Listening on port %d...\n", PORT);

    char buf[64];
    while(1)
    {
        int n = recvfrom(sock, buf, sizeof(buf)-1, 0, NULL, NULL);
        if (n > 0) 
        {
            buf[n] = '\0';
            handleCommand(buf);
        }
    }
    return 0;
}
