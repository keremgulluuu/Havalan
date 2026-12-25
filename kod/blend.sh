B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; s=$1; shift; "$B" -b -P $s -- "$@" 2>&1 | grep -E "Error|Traceback|line [0-9]+|Saved" | tail -${KUY:-4}
