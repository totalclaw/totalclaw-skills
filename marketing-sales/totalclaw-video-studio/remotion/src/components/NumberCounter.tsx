import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

type Props = {
  to: number;
  prefix?: string;
  suffix?: string;
  duration?: number; // 滚动持续帧数，默认 18
  style?: React.CSSProperties;
};

/** 数字从 0 滚到目标值，带 spring 弹性。爆款必备视觉锚点。 */
export const NumberCounter: React.FC<Props> = ({
  to,
  prefix = "",
  suffix = "",
  duration = 18,
  style = {},
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const progress = spring({
    frame,
    fps,
    from: 0,
    to: 1,
    config: { damping: 14, stiffness: 180, mass: 0.5 },
    durationInFrames: duration,
  });

  const value = Math.round(progress * to);

  // 数字稍大且更"金属"感
  return (
    <span
      style={{
        color: "#FFD83D",
        fontWeight: 900,
        fontSize: "120%",
        textShadow:
          "0 0 22px rgba(255,200,40,0.95), 0 2px 0 rgba(0,0,0,0.95)",
        letterSpacing: 1,
        ...style,
      }}
    >
      {prefix}
      {value}
      {suffix}
    </span>
  );
};
