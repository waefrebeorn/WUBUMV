#define _POSIX_C_SOURCE 200809L
/* timeline_frames: understand input video -> beat frames + recreation plan.
   usage: timeline_frames VIDEO OUTDIR [fps]  extracts frames, writes plan.csv */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){if(argc<3||!strcmp(argv[1],"--help")){printf("usage: timeline_frames VIDEO OUTDIR [fps]\n");return argc<3?2:0;}
double fps=argc>3?atof(argv[3]):0.5;char cmd[4096];
snprintf(cmd,sizeof cmd,"mkdir -p '%s' && ffmpeg -v error -i '%s' -vf fps=%f '%s/frame_%%05d.jpg'",argv[2],argv[1],fps,argv[2]);
if(system(cmd))return 2;
snprintf(cmd,sizeof cmd,"ls '%s'/frame_*.jpg | wc -l",argv[2]);FILE*p=popen(cmd,"r");int n=0;if(p){if(fscanf(p,"%d",&n)!=1)n=0;pclose(p);}
char path[2048];snprintf(path,sizeof path,"%s/plan.csv",argv[2]);FILE*f=fopen(path,"w");if(!f)return 2;
fprintf(f,"start,end,type,event,frame\n"); /* type/event are TODO: agent reads frame, sets sing|action + lyric event, taste_gate must pass */
for(int i=0;i<n;i++)fprintf(f,"%.2f,%.2f,action,recreate frame %d,%s/frame_%05d.jpg\n",i/fps,(i+1)/fps,i+1,argv[2],i+1);
fclose(f);printf("%d timeline frames -> %s/plan.csv (bind refs, likeness101, taste_gate plan)\n",n,argv[2]);return 0;}
