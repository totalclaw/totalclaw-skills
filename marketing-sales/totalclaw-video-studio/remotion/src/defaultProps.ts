export type Slide = {
  src: string;          // 图片绝对路径或 staticFile()
  durationSec: number;  // 该图持续秒数
  zoom?: "in" | "out" | "left" | "right";
};

export type Caption = {
  startSec: number;
  endSec: number;
  text: string;
  highlight?: string;   // 关键词单独放大变色，如 "¥88" / "足浴"
  style?: "default" | "hook" | "cta";
};

export type PriceTagSpec = {
  price: number;
  label?: string;
  x: number;          // 百分比
  y: number;
  startSec: number;
  endSec: number;
  pointToAngle?: number;
};

export type SlideshowProps = {
  slides: Slide[];
  captions: Caption[];
  bgmSrc?: string;
  totalDurationSec: number;
  width: number;
  height: number;
  storeName?: string;       // CTA 帧用，比如 "花涤·诚"
  locationPin?: string;     // 左上角常驻定位，如 "静安寺地铁8分钟"
  priceTags?: PriceTagSpec[];
  hookGlitch?: boolean;     // 是否开启钩子帧 glitch（默认开）
};

export const defaultProps: SlideshowProps = {
  slides: [
    { src: "", durationSec: 3.2, zoom: "in" },
    { src: "", durationSec: 3.2, zoom: "out" },
    { src: "", durationSec: 3.2, zoom: "left" },
    { src: "", durationSec: 3.2, zoom: "right" },
    { src: "", durationSec: 3.2, zoom: "in" },
    { src: "", durationSec: 3.2, zoom: "out" },
  ],
  captions: [
    { startSec: 0.3, endSec: 3.0, text: "钩子文案", style: "hook" },
    { startSec: 3.5, endSec: 6.4, text: "承诺文案", highlight: "¥88" },
    { startSec: 6.7, endSec: 9.6, text: "反差文案", highlight: "足浴" },
    { startSec: 9.9, endSec: 12.8, text: "氛围文案" },
    { startSec: 13.1, endSec: 16.0, text: "情感文案 🦜" },
    { startSec: 16.3, endSec: 19.2, text: "📍 店名｜地址", style: "cta" },
  ],
  totalDurationSec: 19.5,
  width: 1080,
  height: 1920,
  storeName: "",
  locationPin: "",
  priceTags: [],
  hookGlitch: true,
};
