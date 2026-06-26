import React from "react";
import {
  AbsoluteFill,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
  random,
} from "remotion";

type Props = {
  durationFrames?: number; // 整体生效持续帧数（默认 ~12 帧 = 0.4s @30fps）
};

/**
 * 钩子帧前 0.4s：RGB 分离 + 短暂震动 + 黑白闪烁，
 * 制造"卧槽这是啥"的瞬间停留。
 *
 * 用法：套在第一张 slide 上面（zIndex 高一些）。
 * 0.4s 后自动隐藏。
 */
export const HookGlitch: React.FC<Props> = ({ durationFrames = 12 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // 前 3 帧（0.1s）完全干净 — 给平台抽封面用。否则首帧是 RGB shift / 黑闪
  // 小红书默认抽视频第一帧做封面，所以这几帧必须漂亮
  const START_FRAME = 3;
  if (frame < START_FRAME) return null;
  if (frame >= START_FRAME + durationFrames) return null;
  const localFrame = frame - START_FRAME;

  // 强度随时间衰减
  const intensity = interpolate(localFrame, [0, durationFrames], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // 抖动偏移（每帧随机）
  const shakeX = (random(`gx-${localFrame}`) - 0.5) * 26 * intensity;
  const shakeY = (random(`gy-${localFrame}`) - 0.5) * 14 * intensity;

  // RGB 分离的偏移（红蓝两层错位）
  const rgbOffset = 14 * intensity;

  // 短暂黑色闪烁（基于 local frame，强度也降低）
  const flash = localFrame < 2 ? 0.35 : localFrame < 4 ? 0.0 : localFrame < 6 ? 0.18 : 0;

  return (
    <AbsoluteFill
      style={{
        pointerEvents: "none",
        zIndex: 99,
        transform: `translate(${shakeX}px, ${shakeY}px)`,
      }}
    >
      {/* 红色错位层 */}
      <AbsoluteFill
        style={{
          background: `repeating-linear-gradient(0deg, rgba(255,0,80,${0.06 * intensity}) 0px, rgba(255,0,80,${0.06 * intensity}) 2px, transparent 2px, transparent 5px)`,
          mixBlendMode: "screen",
          transform: `translateX(${rgbOffset}px)`,
        }}
      />
      {/* 青色错位层 */}
      <AbsoluteFill
        style={{
          background: `repeating-linear-gradient(0deg, rgba(0,220,255,${0.06 * intensity}) 0px, rgba(0,220,255,${0.06 * intensity}) 2px, transparent 2px, transparent 5px)`,
          mixBlendMode: "screen",
          transform: `translateX(-${rgbOffset}px)`,
        }}
      />
      {/* 黑闪 */}
      {flash > 0 ? (
        <AbsoluteFill style={{ background: `rgba(0,0,0,${flash})` }} />
      ) : null}
    </AbsoluteFill>
  );
};
