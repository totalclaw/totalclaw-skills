import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";

/** 顶部 4px 进度条，Reels 风。引导用户"看完它"。 */
export const TopProgressBar: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const pct = interpolate(frame, [0, durationInFrames - 1], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        top: 0,
        left: 0,
        right: 0,
        height: 4,
        background: "rgba(255,255,255,0.18)",
        pointerEvents: "none",
        zIndex: 100,
      }}
    >
      <div
        style={{
          height: "100%",
          width: `${pct}%`,
          background:
            "linear-gradient(90deg, #FFD83D 0%, #FF6FAE 50%, #FF2E63 100%)",
          boxShadow: "0 0 12px rgba(255,216,61,0.7)",
        }}
      />
    </div>
  );
};
