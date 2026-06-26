import React from "react";
import { AbsoluteFill, Audio, Sequence, Series, staticFile, useVideoConfig } from "remotion";
import { Slide as SlideC } from "./components/Slide";
import { CaptionLayer } from "./components/CaptionLayer";
import { LightLeak } from "./components/LightLeak";
import { Vignette } from "./components/Vignette";
import { TopProgressBar } from "./components/TopProgressBar";
import { LocationPin } from "./components/LocationPin";
import { PriceTag } from "./components/PriceTag";
import { HookGlitch } from "./components/HookGlitch";
import { SlideshowProps } from "./defaultProps";

export const SlideshowVideo: React.FC<SlideshowProps> = ({
  slides,
  captions,
  bgmSrc,
  totalDurationSec,
  storeName,
  locationPin,
  priceTags,
  hookGlitch,
}) => {
  const { fps } = useVideoConfig();

  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {/* 图片幻灯片层 */}
      <Series>
        {slides.map((s, i) => (
          <Series.Sequence
            key={i}
            durationInFrames={Math.round(s.durationSec * fps)}
          >
            <SlideC src={s.src} zoom={s.zoom ?? "in"} index={i} />
          </Series.Sequence>
        ))}
      </Series>

      {/* 暗角 */}
      <Vignette />

      {/* 光晕（叠加在转场附近） */}
      <LightLeak slides={slides} />

      {/* 钩子帧 glitch（前 0.4s） */}
      {hookGlitch !== false ? <HookGlitch /> : null}

      {/* 价格贴纸（指定时间窗口内出现） */}
      {(priceTags ?? []).map((p, i) => {
        const fromFrame = Math.round(p.startSec * fps);
        const dur = Math.max(1, Math.round((p.endSec - p.startSec) * fps));
        return (
          <Sequence key={i} from={fromFrame} durationInFrames={dur}>
            <PriceTag {...p} />
          </Sequence>
        );
      })}

      {/* 左上角定位 pin（全片常驻） */}
      {locationPin ? <LocationPin text={locationPin} /> : null}

      {/* 顶部进度条 */}
      <TopProgressBar />

      {/* 字幕层 */}
      <CaptionLayer captions={captions} storeName={storeName} />

      {/* BGM */}
      {bgmSrc ? (
        <Audio
          src={bgmSrc.startsWith("http") || bgmSrc.startsWith("/") ? bgmSrc : staticFile(bgmSrc)}
          volume={0.4}
        />
      ) : null}
    </AbsoluteFill>
  );
};
