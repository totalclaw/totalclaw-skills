import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { NumberCounter } from "./NumberCounter";

type Props = {
  price: number;
  label?: string;       // 例如 "下午茶套餐"
  x: number;            // 0-100 百分比定位
  y: number;
  /** 指向画面的角度（度）：贴纸朝哪边伸出虚线指向商品 */
  pointToAngle?: number;
};

/**
 * 黄色圆角价格贴纸（探店爆款常见）。
 * 贴纸自身 spring 弹入，数字滚动。可附带虚线指向商品。
 */
export const PriceTag: React.FC<Props> = ({
  price,
  label,
  x,
  y,
  pointToAngle,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const intro = spring({
    frame,
    fps,
    from: 0,
    to: 1,
    config: { damping: 10, stiffness: 220, mass: 0.4 },
    durationInFrames: 14,
  });

  const scale = 0.4 + intro * 0.6;
  const rotate = (1 - intro) * 20 - 10;

  return (
    <div
      style={{
        position: "absolute",
        left: `${x}%`,
        top: `${y}%`,
        transform: `translate(-50%, -50%) scale(${scale}) rotate(${rotate}deg)`,
        opacity: intro,
        pointerEvents: "none",
      }}
    >
      {/* 虚线指引（如果指定角度） */}
      {pointToAngle !== undefined ? (
        <div
          style={{
            position: "absolute",
            left: "50%",
            top: "50%",
            width: 140,
            height: 0,
            borderTop: "3px dashed rgba(255,216,61,0.92)",
            transform: `translate(0, 0) rotate(${pointToAngle}deg)`,
            transformOrigin: "0 50%",
          }}
        />
      ) : null}

      {/* 价格贴纸主体 */}
      <div
        style={{
          background: "linear-gradient(135deg, #FFE54E 0%, #FFB814 100%)",
          color: "#1a1a1a",
          padding: "12px 22px",
          borderRadius: 14,
          fontWeight: 900,
          fontFamily:
            '"PingFang SC", "Hiragino Sans GB", sans-serif',
          boxShadow:
            "0 8px 24px rgba(0,0,0,0.45), 0 0 0 3px rgba(255,255,255,0.95) inset",
          minWidth: 110,
          textAlign: "center",
          letterSpacing: 1,
          fontSize: 38,
          lineHeight: 1.05,
        }}
      >
        {label ? (
          <div style={{ fontSize: 20, fontWeight: 700, marginBottom: 2 }}>
            {label}
          </div>
        ) : null}
        <NumberCounter
          to={price}
          prefix="¥"
          style={{
            color: "#1a1a1a",
            textShadow: "none",
            fontSize: 48,
          }}
        />
      </div>
    </div>
  );
};
