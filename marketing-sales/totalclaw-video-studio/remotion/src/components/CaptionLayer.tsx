import React from "react";
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Caption } from "../defaultProps";

type Props = {
  captions: Caption[];
  storeName?: string;
};

export const CaptionLayer: React.FC<Props> = ({ captions, storeName }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  return (
    <>
      {captions.map((c, i) => {
        if (t < c.startSec || t > c.endSec) return null;
        const localFrame = frame - Math.round(c.startSec * fps);
        const lifeFrames = Math.round((c.endSec - c.startSec) * fps);
        return (
          <SingleCaption
            key={i}
            caption={c}
            localFrame={localFrame}
            lifeFrames={lifeFrames}
            fps={fps}
            isCta={c.style === "cta"}
            isHook={c.style === "hook"}
          />
        );
      })}
    </>
  );
};

const SingleCaption: React.FC<{
  caption: Caption;
  localFrame: number;
  lifeFrames: number;
  fps: number;
  isCta: boolean;
  isHook: boolean;
}> = ({ caption, localFrame, lifeFrames, fps, isCta, isHook }) => {
  // 入场 spring（前 12 帧弹出）
  const intro = spring({
    frame: localFrame,
    fps,
    from: 0,
    to: 1,
    config: { damping: 12, stiffness: 220, mass: 0.4 },
    durationInFrames: 14,
  });

  // 退场（最后 8 帧淡出 + 下沉）
  const exit = interpolate(
    localFrame,
    [lifeFrames - 10, lifeFrames],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  // CTA 持续脉冲
  const ctaPulse = isCta
    ? 1 + Math.sin((localFrame / fps) * 4) * 0.05
    : 1;

  const opacity = intro * exit;
  const scale = (0.6 + intro * 0.4) * ctaPulse;
  const ty = (1 - intro) * 60; // 从下方滑入 60px

  // 拆词：把 highlight 关键词单独放大变色
  const renderText = () => {
    if (!caption.highlight || !caption.text.includes(caption.highlight)) {
      return <span>{caption.text}</span>;
    }
    const parts = caption.text.split(caption.highlight);
    return (
      <>
        {parts[0]}
        <span
          style={{
            color: "#FFD83D",
            fontSize: "120%",
            fontWeight: 900,
            textShadow:
              "0 0 18px rgba(255,200,40,0.85), 0 0 4px rgba(0,0,0,0.9)",
            margin: "0 4px",
            display: "inline-block",
            transform: `scale(${1 + Math.sin((localFrame / fps) * 6) * 0.04})`,
          }}
        >
          {caption.highlight}
        </span>
        {parts[1]}
      </>
    );
  };

  // CTA 帧 = 居中、超大、加底部条
  const bottomOffset = isCta ? "30%" : "16%";

  // 颜色方案
  const bg = isCta
    ? "linear-gradient(180deg, rgba(255,46,99,0.92) 0%, rgba(255,80,130,0.92) 100%)"
    : isHook
      ? "linear-gradient(180deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0.85) 100%)"
      : "rgba(0,0,0,0)";
  const color = "#fff";
  const fontSize = isCta ? 76 : isHook ? 62 : 56;
  const padding = isCta ? "26px 40px" : isHook ? "20px 28px" : "0";
  const borderRadius = isCta ? 22 : isHook ? 16 : 0;

  return (
    <AbsoluteFill
      style={{
        justifyContent: "flex-end",
        alignItems: "center",
        paddingBottom: bottomOffset,
        pointerEvents: "none",
      }}
    >
      <div
        style={{
          opacity,
          transform: `translateY(${ty}px) scale(${scale})`,
          color,
          fontSize,
          fontWeight: 900,
          fontFamily:
            '"PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif',
          letterSpacing: 1,
          textAlign: "center",
          lineHeight: 1.15,
          maxWidth: "92%",
          background: bg,
          padding,
          borderRadius,
          textShadow:
            "0 4px 0 rgba(0,0,0,0.95), 0 0 22px rgba(0,0,0,0.7), 0 0 8px rgba(0,0,0,0.95)",
          WebkitTextStroke: isCta ? "0px" : "2px rgba(0,0,0,0.85)",
          boxShadow: isCta
            ? "0 14px 48px rgba(255,46,99,0.45), 0 0 0 4px rgba(255,255,255,0.18) inset"
            : isHook
              ? "0 10px 40px rgba(0,0,0,0.5)"
              : "none",
        }}
      >
        {renderText()}
      </div>
    </AbsoluteFill>
  );
};
