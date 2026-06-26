import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

type Props = {
  src: string;
  zoom: "in" | "out" | "left" | "right";
  index: number;
};

export const Slide: React.FC<Props> = ({ src, zoom, index }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();

  // 首段加 "punch" 入场：spring 缩放从 1.18 -> 1.0
  const punchScale = spring({
    frame,
    fps,
    from: 1.18,
    to: 1.0,
    config: { damping: 18, stiffness: 140, mass: 0.6 },
    durationInFrames: 14,
  });

  // 持续缓推（Ken Burns）
  const t = frame / durationInFrames;
  const slowZoom = zoom === "out" ? 1.10 - t * 0.10 : 1.0 + t * 0.10;
  const offsetX =
    zoom === "left" ? -30 * t : zoom === "right" ? 30 * t : 0;
  const offsetY = 0;

  // 入场淡入：第 1 张图（封面帧）不淡入，直接全亮，给平台抽缩略图用
  // 之后的图保持淡入，让转场更柔和
  const fadeIn = index === 0
    ? 1
    : interpolate(frame, [0, 6], [0, 1], { extrapolateRight: "clamp" });

  const finalScale =
    index === 0 ? punchScale * slowZoom : slowZoom;

  return (
    <AbsoluteFill style={{ overflow: "hidden", opacity: fadeIn }}>
      <div
        style={{
          width: "100%",
          height: "100%",
          transform: `scale(${finalScale}) translate(${offsetX}px, ${offsetY}px)`,
          transformOrigin: "center center",
          willChange: "transform",
        }}
      >
        <Img
          src={src.startsWith("http") || src.startsWith("/") ? src : staticFile(src)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            // 抖音同款滤镜：增饱 + 亮度
            filter: "saturate(1.2) contrast(1.06) brightness(1.03)",
          }}
        />
      </div>
    </AbsoluteFill>
  );
};
