#!/bin/bash
# Render a comp in parallel parts and check every part (macOS).
# Usage: render_parts.sh project.aep COMP last_frame OUTPUT_FOLDER [parts=3]
# Joins into OUTPUT_FOLDER/joined.mov when ffmpeg is installed. Save the project first.
set -uo pipefail
[ $# -ge 4 ] || { echo "Usage: render_parts.sh project.aep COMP last_frame OUTPUT_FOLDER [parts]" >&2; exit 2; }
P="$1"; C="$2"; L="$3"; O="$4"; N="${5:-3}"; mkdir -p "$O"
AR="$(ls -d /Applications/Adobe\ After\ Effects\ */aerender 2>/dev/null | sort | tail -1)"
[ -x "$AR" ] || { echo "aerender was not found" >&2; exit 1; }
S=$(( (L + N) / N ))
part() {
  local n i=$1 a=$(( $1 * S )) b=$(( $1 * S + S - 1 )); [ $b -gt "$L" ] && b=$L
  mkdir -p "$O/part$i"; cp "$P" "$O/part$i/p.aep"; sleep $(( i * 2 ))
  for t in 1 2; do # several renders starting together can fail to create their file, so retry
    "$AR" -project "$O/part$i/p.aep" -comp "$C" -s $a -e $b -RStemplate "Best Settings" -OMtemplate "High Quality" -output "$O/part$i/out.mov" > "$O/part$i/log.txt" 2>&1
    # aerender can write an empty file and still exit normally, so check the log and the frame count
    if ! grep -aqiE 'error code|unable to render|aerender error' "$O/part$i/log.txt" && [ -s "$O/part$i/out.mov" ]; then
      if command -v ffprobe >/dev/null; then
        n=$(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$O/part$i/out.mov" 2>/dev/null)
        [ "$n" = $(( b - a + 1 )) ] || { echo "part $i has ${n:-0} of $(( b - a + 1 )) frames, retrying" >&2; continue; }
      fi
      echo "part $i ok (frames $a-$b)"; return 0
    fi
  done
  echo "part $i FAILED, see $O/part$i/log.txt" >&2; return 1
}
ok=1; pids=(); for i in $(seq 0 $((N - 1))); do part $i & pids+=($!); done
for p in "${pids[@]}"; do wait "$p" || ok=0; done
[ $ok = 1 ] || exit 1
if command -v ffmpeg >/dev/null; then
  : > "$O/list.txt"; for i in $(seq 0 $((N - 1))); do echo "file 'part$i/out.mov'" >> "$O/list.txt"; done
  ffmpeg -v error -y -f concat -safe 0 -i "$O/list.txt" -map 0:v -c copy "$O/joined.mov" && echo "joined $O/joined.mov"
fi
