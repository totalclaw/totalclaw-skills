import React from "react";
import { Composition, getInputProps } from "remotion";
import { SlideshowVideo } from "./SlideshowVideo";
import { defaultProps } from "./defaultProps";

const FPS = 30;

export const RemotionRoot: React.FC = () => {
  // 从 --props 注入的输入推断时长 + 尺寸
  const input = getInputProps() as any;
  const props = { ...defaultProps, ...input };
  const totalSec: number = props.totalDurationSec ?? defaultProps.totalDurationSec;
  const w: number = props.width ?? 1080;
  const h: number = props.height ?? 1920;

  return (
    <>
      <Composition
        id="SlideshowVideo"
        component={SlideshowVideo as any}
        durationInFrames={Math.ceil(totalSec * FPS)}
        fps={FPS}
        width={w}
        height={h}
        defaultProps={defaultProps as any}
      />
    </>
  );
};
