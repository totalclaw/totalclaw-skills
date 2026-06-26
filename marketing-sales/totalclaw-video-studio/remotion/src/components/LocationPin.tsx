import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";

type Props = {
  text: string;
};

/** 左上角常驻定位 pin。强提示可达性。 */
export const LocationPin: React.FC<Props> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // 入场：前 0.5s 从左侧滑入
  const intro = interpolate(frame, [0, 15], [-300, 0], {
    extrapolateRight: "clamp",
  });
  const opacity = interpolate(frame, [0, 15], [0, 1], {
    extrapolateRight: "clamp",
  });

  // 持续轻微脉冲（每 90 帧呼吸一次）
  const pulse = 1 + Math.sin((frame / fps) * 2.5) * 0.04;

  return (
    <div
      style={{
        position: "absolute",
        top: 60,
        left: 36,
        transform: `translateX(${intro}px) scale(${pulse})`,
        transformOrigin: "left center",
        opacity,
        background: "rgba(0,0,0,0.78)",
        color: "#fff",
        padding: "10px 18px 10px 14px",
        borderRadius: 999,
        fontFamily:
          '"PingFang SC", "Hiragino Sans GB", sans-serif',
        fontWeight: 700,
        fontSize: 26,
        letterSpacing: 0.5,
        display: "flex",
        alignItems: "center",
        gap: 6,
        boxShadow: "0 4px 18px rgba(0,0,0,0.5)",
        backdropFilter: "blur(6px)",
        pointerEvents: "none",
      }}
    >
      <span style={{ fontSize: 28 }}>📍</span>
      <span>{text}</span>
    </div>
  );
};
