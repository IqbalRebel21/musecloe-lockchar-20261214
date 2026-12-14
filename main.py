"""Write one reusable AI-video formula that locks an animated character."""
import os

ENTRY = (
    "LOCK LOOK:swap [slots] only\n"
    "1 REF SHEET front/side/back,6 expr,4 poses,hands. "
    "ID='Mira:round face,amber eyes,black bob hair+red clip,"
    "teal hoodie #0E7C86,cream shorts,3.5-head'; "
    "palette/props frozen; hero+face refs.\n"
    "2 SHOT '[character ID verbatim],[action/emotion],"
    "[camera WS/MS/CU+move],[place],[lighting],[style flat 2D,thick outline] "
    "negative:face morph,extra fingers,outfit change,text'. "
    "Refs hero+prev(id.8,style.6); same seed+LoRA/adapter MIRA01 "
    "if avail; vary 1 thing/shot.\n"
    "3 CONTINUITY storyboard; lock wardrobe/props/bg; "
    "start prev last frame; match eyeline; cut on action,6-12f handles.\n"
    "4 SOUND 60s voice ref; lock pitch/pace/accent,temp .3; "
    "lines 2.5w/s+pauses; VO first,lip-sync to it; ambience -24dB,"
    "music -18dB duck,SFX on action only.\n"
    "5 FINISH best-of-4,no drift; inpaint face/hands,deflicker+"
    "denoise,interpolate 12>24fps,upscale 2x last; export "
    "1080p H.264 12Mbps,AAC 48kHz,-14LUFS.\n"
    "FIX drift:+ref/LoRA,-motion; flicker:same seed+denoise; "
    "lip-slip:shorten/re-time; mush:upscale less."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
