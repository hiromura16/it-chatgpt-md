# 診断ページパターン

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/examples/diagnostic-page-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/examples/diagnostic-page-pattern.md`

# 診断ページパターン

``````text
import { Prober } from "@zoom/probesdk";

const prober = new Prober();

export async function runDeviceChecks(videoCanvas) {
  const permission = await prober.requestMediaDevicePermission({ audio: true, video: true });
  if (permission.error) return { ok: false, stage: "permission", error: permission.error };

  const devices = await prober.requestMediaDevices();
  if (devices.error) return { ok: false, stage: "devices", error: devices.error };

  const cameraId = devices.devices?.find((d) => d.kind === "videoinput")?.deviceId || "default";
  const micId = devices.devices?.find((d) => d.kind === "audioinput")?.deviceId || "default";
  const speakerId = devices.devices?.find((d) => d.kind === "audiooutput")?.deviceId;

  const audioResult = await prober.diagnoseAudio(
    { audio: { deviceId: micId }, video: false },
    { audio: { deviceId: speakerId }, video: false },
    5000
  );

  const videoResult = await prober.diagnoseVideo(
    { video: { deviceId: cameraId } },
    { rendererType: 2, target: videoCanvas }
  );

  return { ok: true, devices: devices.devices, audioResult, videoResult };
}

export function cleanupStream(stream) {
  prober.releaseMediaStream(stream);
  prober.cleanup();
}
``````

## 補足

- `rendererType` 対象の要件は、選択したレンダラーに一致する必要があります。
- 診断が完了すると、常にメディアストリームを解放します。

---

<details>
<summary>原文を開く</summary>

````text
# Diagnostic Page Pattern

```javascript
import { Prober } from "@zoom/probesdk";

const prober = new Prober();

export async function runDeviceChecks(videoCanvas) {
  const permission = await prober.requestMediaDevicePermission({ audio: true, video: true });
  if (permission.error) return { ok: false, stage: "permission", error: permission.error };

  const devices = await prober.requestMediaDevices();
  if (devices.error) return { ok: false, stage: "devices", error: devices.error };

  const cameraId = devices.devices?.find((d) => d.kind === "videoinput")?.deviceId || "default";
  const micId = devices.devices?.find((d) => d.kind === "audioinput")?.deviceId || "default";
  const speakerId = devices.devices?.find((d) => d.kind === "audiooutput")?.deviceId;

  const audioResult = await prober.diagnoseAudio(
    { audio: { deviceId: micId }, video: false },
    { audio: { deviceId: speakerId }, video: false },
    5000
  );

  const videoResult = await prober.diagnoseVideo(
    { video: { deviceId: cameraId } },
    { rendererType: 2, target: videoCanvas }
  );

  return { ok: true, devices: devices.devices, audioResult, videoResult };
}

export function cleanupStream(stream) {
  prober.releaseMediaStream(stream);
  prober.cleanup();
}
```

## Notes

- `rendererType` target requirements must match chosen renderer.
- Always release media streams when diagnostics are complete.
````

</details>
