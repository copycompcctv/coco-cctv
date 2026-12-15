import type { CapacitorConfig } from "@capacitor/cli";

const config: CapacitorConfig = {
  appId: "id.copycomputer.cococctv",
  appName: "Coco CCTV",
  webDir: "dist",
  bundledWebRuntime: false,
  backgroundColor: "#111214",
  ios: {
    contentInset: "automatic"
  },
  android: {
    allowMixedContent: false
  }
};

export default config;
