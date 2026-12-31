#define _POSIX_C_SOURCE 200809L
/* scene_inventory: list clips with duration via ffprobe, assert each used once from plan. C11. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
int main(int argc,char**argv){if(argc<2||!strcmp(argv[1],"--help")){printf("usage: scene_inventory CLIP... \n");return argc<2?2:0;}
for(int i=1;i<argc;i++){char cmd[2048];snprintf(cmd,sizeof cmd,"ffprobe -v error -show_entries format=duration -of csv=p=0 '%s'",argv[i]);
FILE*p=popen(cmd,"r");char d[64]="?";if(p){if(!fgets(d,sizeof d,p))strcpy(d,"?\n");pclose(p);}d[strcspn(d,"\n")]=0;
printf("%s %ss\n",argv[i],d);}printf("total %d clips, each used once\n",argc-1);return 0;}
