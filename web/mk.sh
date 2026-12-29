cd ${SMERALDO:-.}/web; M=$PWD/src/mgba-0.10.2; mkdir -p o; cat > o/version.c <<'V'
#include <mgba/core/version.h>
MGBA_EXPORT const char* const gitCommit="";MGBA_EXPORT const char* const gitCommitShort="";MGBA_EXPORT const char* const gitBranch="";MGBA_EXPORT const int gitRevision=0;
MGBA_EXPORT const char* const binaryName="mgba";MGBA_EXPORT const char* const projectName="mGBA";MGBA_EXPORT const char* const projectVersion="0.10.2";
V
S="$M/src/arm/arm.c $M/src/arm/decoder*.c $M/src/arm/isa-arm.c $M/src/arm/isa-thumb.c"
for f in bitmap-cache cache-set cheats config core directories input interface lockstep log map-cache mem-search rewind serialize sync thread tile-cache timing;do S="$S $M/src/core/$f.c";done
S="$S $M/src/gb/audio.c"; for f in audio bios cheats core dma gba hle-bios input io memory overrides savedata serialize sharkport sio timer video;do S="$S $M/src/gba/$f.c";done
S="$S $M/src/gba/cart/*.c $M/src/gba/cheats/*.c $M/src/gba/renderers/cache-set.c $M/src/gba/renderers/common.c $M/src/gba/renderers/software-*.c $M/src/gba/renderers/video-software.c $M/src/gba/sio/gbp.c $M/src/gba/sio/joybus.c $M/src/gba/sio/lockstep.c $M/src/gba/extra/*.c"
for f in circle-buffer configuration crc32 formatting gbk-table hash string table vfs convolve elf-read export patch patch-fast patch-ips patch-ups ring-fifo text-codec memory;do S="$S $M/src/util/$f.c";done
S="$S $M/src/util/vfs/vfs-mem.c $M/src/util/vfs/vfs-fifo.c $M/src/util/vfs/vfs-fd.c $M/src/util/vfs/vfs-dirent.c $M/src/third-party/blip_buf/blip_buf.c $M/src/third-party/inih/ini.c $M/src/feature/video-logger.c o/version.c w.c"
F="-O3 -I$M/include -I$M/src -I$M/src/third-party/inih -DM_CORE_GBA -DDISABLE_THREADING -DENABLE_VFS -DENABLE_VFS_FD -DENABLE_DIRECTORIES -DHAVE_STRDUP -DHAVE_STRNDUP -DHAVE_STRLCPY -DHAVE_LOCALTIME_R -DHAVE_LOCALE -DHAVE_STRTOF_L -DHAVE_USELOCALE -DHAVE_SETLOCALE -D_GNU_SOURCE -DM_PI=3.141592653589793 -w"
i=0; for s in $S; do echo $s; done | xargs -P4 -I{} sh -c 'emcc '"$F"' -c {} -o o/$(echo {} | md5sum | cut -c1-10).o 2>>o/err || echo ERR {}'
emcc -O3 o/*.o -o mgba.js -s MODULARIZE=1 -s EXPORT_NAME=MGBA -s ALLOW_MEMORY_GROWTH=1 -s INITIAL_MEMORY=134217728 -s SINGLE_FILE=1 -s ENVIRONMENT=web,node -s FILESYSTEM=1 -s EXPORTED_RUNTIME_METHODS=HEAPU8,HEAP16 -s ERROR_ON_UNDEFINED_SYMBOLS=1
ls -la mgba.js
