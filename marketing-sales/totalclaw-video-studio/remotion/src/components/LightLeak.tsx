import React from "react";
import {
  AbsoluteFill,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Slide as SlideT } from "../defaultProps";

type Props = {
  slides: SlideT[];
};

/**
 * 在每张幻灯片切换点附近用一个软的橙色/紫色光晕扫过去，
 * 模仿 AE / 剪映 模板里的"漏光转场"。
 */
export const LightLeak: React.FC<Props> = ({ slides }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // 计算各切换点（秒）
  const transitions: number[] = [];
  let acc = 0;
  for (let i = 0; i < slides.length - 1; i++) {
    acc += slides[i].durationSec;
    transitions.push(acc);
  }

  const currentSec = frame / fps;
  const leakDur = 0.45; // 每次光晕持续 0.45 秒

  // 找最近一次光晕
  let opacity = 0;
  let hue = 30;
  for (let i = 0; i < transitions.length; i++) {
    const t = transitions[i];
    if (currentSec >= t - leakDur / 2 && currentSec <= t + leakDur / 2) {
      const localT = (currentSec - (t - leakDur / 2)) / leakDur; // 0..1
      // 三角形 envelope
      opacity = (1 - Math.abs(localT - 0.5) * 2) * 0.75;
      hue = (i * 60 + 20) % 360;
      break;
    }
  }

  if (opacity <= 0) return null;

  return (
    <AbsoluteFill
      style={{
        background: `radial-gradient(circle at 30% 50%, hsla(${hue}, 95%, 65%, ${opacity}) 0%, transparent 60%), radial-gradient(circle at 80% 60%, hsla(${(hue + 40) % 360}, 95%, 70%, ${opacity * 0.7}) 0%, transparent 55%)`,
        mixBlendMode: "screen",
        pointerEvents: "none",
      }}
    />
  );
};
