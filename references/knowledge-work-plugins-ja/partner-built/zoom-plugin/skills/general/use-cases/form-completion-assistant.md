# フォーム完成アシスタント(共同ブラウジング)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/form-completion-assistant.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/form-completion-assistant.md`

# フォーム完成アシスタント(共同ブラウジング)

視覚的援助とプライバシー保護された共同ブラウジングを使用して、リアルタイムで複雑なフォームを顧客に導きます。

## ユースケースの概要

**問題** : 複雑性、混乱、データの入力に自信がないため、高形態の放棄率。

**解決方法** : ZoomレンズのコブラウスSDKを実装し、プライバシーマスクによる機密顧客データを保護しながらリアルタイムで視覚的なガイダンスを提供します。

**関連スキル**:
- [Zoomレンズの連結SDK](../../cobrowse-sdk/SKILL.ja.md)
- [カスタマーサポート共同閲覧](customer-support-cobrowsing.md)

## ターゲットシナリオ

### 金融サービス
- 融資アプリケーション
- 口座開設フォーム
- 投資アンケート
- 保険の請求

### ヘルスケア
- 患者の摂取形態
- 保険加入
- 医療の歴史アンケート
- テレヘルス登録

### Eコマース
- 複雑なチェックアウトフロー
- B2Bオーダーフォーム
- サブスクリプションのサインアップ
- カスタム製品コンフィギュレータ

## 導入事例

### クイックスタートパターン

``````text
<!DOCTYPE html>
<html>
<head>
  <title>Loan Application - Form Assistant</title>
  <script type="module">
    const ZOOM_SDK_KEY = 'YOUR_SDK_KEY';
    
    // ロード・コブラウスSDK
    (function(r, a, b, f, c, d) {
      r[f] = r[f] || { init: function() { r.ZoomCobrowseSDKInitArgs = arguments }};
      var fragment = a.createDocumentFragment();
      function loadJs(url) {
        c = a.createElement(b);
        d = a.getElementsByTagName(b)[0];
        c["async"] = false;
        c.src = url;
        fragment.appendChild(c);
      }
      loadJs(`https://us01-zcb.zoom.us/static/resource/sdk/${ZOOM_SDK_KEY}/js/2.13.2`);
      d.parentNode.insertBefore(fragment, d);
    })(window, document, "script", "ZoomCobrowseSDK");
  </script>
</head>
<body>
  <div class="form-header">
    <h1>Loan Application</h1>
    <button id="help-btn">Need Help Completing This Form?</button>
  </div>
  
  <form id="loan-application">
    <!-- Step 1: Personal Information -->
    <section class="form-step" data-step="1">
      <h2>Personal Information</h2>
      <input name="firstName" placeholder="First Name" required>
      <input name="lastName" placeholder="Last Name" required>
      <input name="email" type="email" placeholder="Email" required>
      <input name="phone" type="tel" placeholder="Phone Number" required>
    </section>
    
    <!-- Step 2: Sensitive Information (MASKED) -->
    <section class="form-step" data-step="2">
      <h2>Identification</h2>
      <input name="ssn" class="pii-mask" placeholder="SSN" 
             pattern="[0-9]{3}-[0-9]{2}-[0-9]{4}">
      <small>🔒 This field is hidden from support agents</small>
      
      <input name="dob" class="pii-mask" type="date" placeholder="Date of Birth">
      <small>🔒 This field is hidden from support agents</small>
    </section>
    
    <!-- Step 3: Financial Information (PARTIALLY MASKED) -->
    <section class="form-step" data-step="3">
      <h2>Financial Information</h2>
      <input name="income" type="number" placeholder="Annual Income">
      <input name="employer" placeholder="Employer Name">
      
      <input name="accountNumber" class="pii-mask" placeholder="Bank Account Number">
      <small>🔒 This field is hidden from support agents</small>
      
      <input name="routingNumber" class="pii-mask" placeholder="Routing Number">
      <small>🔒 This field is hidden from support agents</small>
    </section>
    
    <!-- Step 4: Loan Details -->
    <section class="form-step" data-step="4">
      <h2>Loan Request</h2>
      <input name="loanAmount" type="number" placeholder="Requested Amount">
      <select name="loanPurpose">
        <option value="">Select Purpose</option>
        <option value="home">Home Purchase</option>
        <option value="auto">Auto Purchase</option>
        <option value="personal">Personal</option>
      </select>
    </section>
  </form>
  
  <div id="help-widget" style="display:none;">
    <p>Share this PIN with your support agent:</p>
    <div id="pin-code"></div>
    <button id="end-session">End Assistance</button>
  </div>
  
  <script>
    let sessionRef = null;
    let currentStep = 1;
    
    const settings = {
      allowAgentAnnotation: true,     // エージェントはフィールドを強調表示できます
      allowCustomerAnnotation: false,
      piiMask: {
        maskType: "custom_input",
        maskCssSelectors: ".pii-mask"  // 機密フィールドを隠す
      }
    };
    
    ZoomCobrowseSDK.init(settings, function({ success, session, error }) {
      if (success) {
        sessionRef = session;
        
        session.on("pincode_updated", (payload) => {
          document.getElementById("pin-code").innerText = payload.pincode;
          document.getElementById("help-widget").style.display = "block";
          
          // オプション: 自動ダイヤルサポートまたは電話番号を表示
          showSupportContact(payload.pincode);
        });
        
        session.on("agent_joined", () => {
          showBanner("Support agent is now helping you");
          trackEvent("form_assistance_started");
        });
        
        session.on("agent_left", () => {
          showBanner("Support agent has left");
          trackEvent("form_assistance_ended");
        });
      }
    });
    
    // ヘルプボタンハンドラ
    document.getElementById("help-btn").addEventListener("click", async () => {
      const response = await fetch("/api/form-assistance-token", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 1,
          formType: "loan_application",
          currentStep: currentStep,
          userId: getOrCreateUserId()
        })
      });
      
      const { token } = await response.json();
      sessionRef.start({ sdkToken: token });
      
      // リクエストしたヘルプを追跡する
      trackEvent("form_help_requested", {
        formType: "loan_application",
        step: currentStep
      });
    });
    
    // エンドセッションハンドラ
    document.getElementById("end-session").addEventListener("click", () => {
      if (sessionRef) {
        sessionRef.end();
        document.getElementById("help-widget").style.display = "none";
      }
    });
    
    // フォームの完了を追跡する
    document.getElementById("loan-application").addEventListener("submit", (e) => {
      e.preventDefault();
      
      trackEvent("form_completed", {
        hadAssistance: sessionRef !== null,
        steps: currentStep
      });
      
      submitForm();
    });
  </script>
</body>
</html>
``````

## 主な機能

### 進歩的なプライバシーのマスキング

感度レベルに基づくマスクフィールド:

``````text
// 層 1: 十分にマスクされる(エージェントに表示されません)
// - SSN、パスワード、クレジットカード
const tier1Fields = ".pii-mask, [data-privacy='full']";

// 層 2: デフォルトでマスク, 同意でマスクすることができます
// - 銀行口座番号、税金ID
const tier2Fields = "[data-privacy='optional']";

const settings = {
  piiMask: {
    maskType: "custom_input",
    maskCssSelectors: tier1Fields,
  }
};
``````

### スマートアノテーションガイダンス

エージェントは、ハイライトとガイドをすることができます:

``````text
<!-- Agent's view shows annotations -->
<style>
  /* 顧客の画面にエージェントの注釈が表示されます */
  .agent-highlight {
    border: 2px solid #0e72ed;
    box-shadow: 0 0 8px rgba(14, 114, 237, 0.6);
  }
</style>
``````

### リアルタイム検証支援

エージェントは、検証エラーをリアルタイムで確認します。

``````text
// 検証ステータスをエージェントに表示
form.addEventListener("blur", (e) => {
  if (e.target.validity.valid) {
    e.target.classList.add("valid");
  } else {
    e.target.classList.add("invalid");
    // エージェントはこれを確認し、ガイダンスを提供できます
  }
}, true);
``````

## ワークフロー例

### 複数ステップフォームのヘルプ

``````text
顧客アジェント
   │                                 │
   │ 1.融資申請書の公開 │
   │(ステップ1、4) │
   │                                 │
   │ 2. ステップ2で禁止 │
   │ 「ヘルプを隠す」をクリック │
   ├──────── 取材依頼ヘルプ │
   │ (PIN:123456) │
   │                                 │
   │ 3. コールサポート │
   │ 「私は助けを必要としています │
   │ 融資申請書 │
   │                                 │
   │ │ 4. エージェントがケースを開ける
   │ PIN:123456 に入力
   │                                 │
   │ ───── エージェントが参加する─────
   │                                 │
   │ 5. エージェントがフォーム(ステップ 2) を閲覧 │
   │ マスクフィールド:SSN、DOB │
   │ 可視:その他すべて │
   │                                 │
   │ │ 6. エージェントはペンツールを使用する
   │ ├────ハイライトフィールド ─────────── ― ハイライト「SSN」
   │ と言う:「あなたのSSNを」
   │                                 │
   │ 7. SSN を入力 │
   │ (エージェントの見方: * **-** -****) │
   │                                 │
   │ │ 8. エージェントが次を強調表示
   │ ├────ハイライト DOB ─────「お誕生日の日を逃す」
   │                                 │
   │ 9. ステップ2を完成させる │
   │ ステップ3に移動する │
   │                                 │
   │ 10. 完成品の形態 │
   │ ───── ─ ───────── ─ ─
   │                                 │
   │ 11 日 時 分 員 │
   │ ├──── セッション終了 ─────
``````

## プライバシー保護パターン

### パターン1:フルマスキング(推奨)

``````text
// すべての機密フィールドは完全に隠されて
const settings = {
  piiMask: {
    maskType: "custom_input",
    maskCssSelectors: ".pii-mask, .sensitive, [data-private]"
  }
};
``````

**用途・用途** : SSN, パスワード, クレジットカード, 医療記録

### パターン2:部分的なマスキング

``````text
// 最後の4桁を表示(ネイティブサポートされていない、カスタム実装が必要です)
function partialMask(value) {
  return '*'.repeat(value.length - 4) + value.slice(-4);
}
``````

**用途・用途** : 電話番号(表示エリアコード)、口座番号

### パターン3:コンテキストマスキング

``````text
// フォームセクションに基づくマスク
function updateMasking(stepNumber) {
  const maskingRules = {
    1: ".none",              // 基本情報にマスクしないように
    2: ".ssn, .dob",         // マスクIDフィールド
    3: ".account, .routing", // マスクの金融分野
    4: ".none"               // 貸出内容にマスクはありません
  };
  
  // SDKの設定を動的に更新
  // Note: 現在のSDKバージョンで再初期化が必要です
}
``````

## 分析と追跡

### 支援効果の測定

``````text
// フォームの補完を追跡/援助なし
const metrics = {
  formType: "loan_application",
  assistanceRequested: true,
  assistanceDuration: 420, // 秒数
  stepWhereHelpRequested: 2,
  completionRate: 1,       // 1 = 完了, 0 = 放棄
  timeToComplete: 1200,    // 秒数
  fieldsModified: 18,
  validationErrors: 2
};

analytics.track("form_completion", metrics);
``````

### 追跡する主要なメートル

1. **フォーム放棄率**
   - 支援の前に: 35%
   - 援助を使って: 8%
   - **73% 改善**

2. **完了までの時間**
   - 援助なし:15分前方
   - 支援: 8分前
   - **47% より速く**

3. **エラー率**
   - 援助なし:3.2エラー/フォーム
   - 助けによって: 0.8 の間違い/形態
   - **75% エラー**

4. **顧客満足度**
   - CSATスコア: 4.7/5
   - NPS: +68

## 統合事例

### Salesforceの統合

``````text
// Salesforce のフォームヘルプセッションをログに
async function logFormAssistance(leadId, sessionData) {
  await salesforce.leads.update(leadId, {
    Form_Assistance_Date__c: new Date(),
    Assistance_Duration__c: sessionData.duration,
    Form_Completed__c: sessionData.completed,
    Agent_Id__c: sessionData.agentId
  });
}
``````

### HubSpotの統合

``````text
// フォームのヘルプのためのアクティビティを作成する
await hubspot.contacts.createActivity(contactId, {
  type: "cobrowse_assistance",
  timestamp: Date.now(),
  properties: {
    form_type: "loan_application",
    duration: sessionDuration,
    completed: formCompleted
  }
});
``````

## 推奨事項

### 1. 明確な助けの制動機

助けボタンを戦略的に配置して下さい:
- フォームのトップ(常に見える)
- 各複合セクションの開始
- 混同フィールドラベル付近

### 2. プライバシー第一主義

- デフォルトでマスク、絶対に必要とすればだけマスク
- フィールドがマスクされると、明確なインジケータが表示されます
- セッション開始前に同意を得る

### 3. 進捗状況保存

``````text
// フォームの状態を援助する前に保存
function saveFormState() {
  const formData = new FormData(document.getElementById("loan-application"));
  localStorage.setItem("form_draft", JSON.stringify(Object.fromEntries(formData)));
}

// ページのリロードに復元
function restoreFormState() {
  const saved = localStorage.getItem("form_draft");
  if (saved) {
    const data = JSON.parse(saved);
    Object.entries(data).forEach(([name, value]) => {
      const field = document.querySelector(`[name="${name}"]`);
      if (field) field.value = value;
    });
  }
}
``````

### 4. エージェントのトレーニング

トレーナーエージェント:
- どのフィールドがマスクされ、表示されているか
- 注釈ツールを効果的に使用する方法
- 複雑なフォームのブレイクを提案するタイミング
- プライバシーの遵守要件

## 共通の課題とソリューション

**チャレンジ** : カスタマーサポートのページに更新 
**解決方法** : オートリコネクションの実装 (参照 [自動接続ガイド](../../cobrowse-sdk/examples/auto-reconnection.md))

**チャレンジ** : エージェントは検証エラーが見つからない 
**解決方法** : マスクされていない視覚表示器を追加:
``````text
field.parentElement.classList.add("has-error");
``````

**チャレンジ** : 複数ページのフォームがセッションを失います 
**解決方法** : ページのナビゲーションを横断してセッションの持続性を使用する:
``````text
const settings = {
  multiTabSessionPersistence: {
    enable: true
  }
};
``````

## コストメリット分析

### コスト
- **ZoomSDK** : 支援分あたり0.05ドル
- **開発実績** : 2-3週間の統合
- **エージェントトレーニング** : エージェント毎の4時間

### メリット
- **減衰放棄の低減** : 35% → 8% = 27% より多くの変換
- **より早く完了** : 15分→8分=47%保存
- **エラーをフェーア** : 投稿エラーの75%削減
- **より高いCSAT** : 4.7/5 満足度スコア

**ROI事例**(1000フォーム/月):
- 前: 650 完了 (35% 放棄)
- 完了後:920件(廃棄率8%)
- 追加変換: 270 /月
- 平均値/変換: $50
- 追加収益:$ 13,500 /月
- SDK の費用:~$500/month
- **ネットの利益: $13,000/月**

## 関連するリソース

- [Zoomレンズの連結SDK](../../cobrowse-sdk/SKILL.ja.md)
- [カスタマーサポート共同閲覧](customer-support-cobrowsing.md)
- [プライバシーのマスキング例](../../cobrowse-sdk/examples/privacy-masking.md)
- [セッションイベント 参照](../../cobrowse-sdk/references/session-events.md)
- [ガイドを始める](../../cobrowse-sdk/get-started.md)

## 次の手順

1. **高放棄フォームの識別** 申請書に
2. **プライバシーに関する要件の見直し** 業界向け
3. **authサーバーの設定** 利用方法 [JWT認証](../../cobrowse-sdk/concepts/jwt-authentication.md)
4. **顧客SDKの統合** 利用方法 [顧客統合](../../cobrowse-sdk/examples/customer-integration.md)
5. **トレーニングサポートエージェント** 共同閲覧およびプライバシー管理について
6. **結果を測定する** 分析に基づく反復

---

<details>
<summary>原文を開く</summary>

````text
# Form Completion Assistant with Co-Browsing

Guide customers through complex forms in real-time using visual assistance and privacy-protected co-browsing.

## Use Case Overview

**Problem**: High form abandonment rates due to complexity, confusion, or lack of confidence in data entry.

**Solution**: Implement Zoom Cobrowse SDK to provide real-time visual guidance while protecting sensitive customer data through privacy masking.

**Related Skills**:
- [Zoom Cobrowse SDK](../../cobrowse-sdk/SKILL.md)
- [Customer Support Co-Browsing](customer-support-cobrowsing.md)

## Target Scenarios

### Financial Services
- Loan applications
- Account opening forms
- Investment questionnaires
- Insurance claims

### Healthcare
- Patient intake forms
- Insurance enrollment
- Medical history questionnaires
- Telehealth registration

### E-Commerce
- Complex checkout flows
- B2B order forms
- Subscription sign-ups
- Custom product configurators

## Implementation

### Quick Start Pattern

```html
<!DOCTYPE html>
<html>
<head>
  <title>Loan Application - Form Assistant</title>
  <script type="module">
    const ZOOM_SDK_KEY = 'YOUR_SDK_KEY';
    
    // Load Cobrowse SDK
    (function(r, a, b, f, c, d) {
      r[f] = r[f] || { init: function() { r.ZoomCobrowseSDKInitArgs = arguments }};
      var fragment = a.createDocumentFragment();
      function loadJs(url) {
        c = a.createElement(b);
        d = a.getElementsByTagName(b)[0];
        c["async"] = false;
        c.src = url;
        fragment.appendChild(c);
      }
      loadJs(`https://us01-zcb.zoom.us/static/resource/sdk/${ZOOM_SDK_KEY}/js/2.13.2`);
      d.parentNode.insertBefore(fragment, d);
    })(window, document, "script", "ZoomCobrowseSDK");
  </script>
</head>
<body>
  <div class="form-header">
    <h1>Loan Application</h1>
    <button id="help-btn">Need Help Completing This Form?</button>
  </div>
  
  <form id="loan-application">
    <!-- Step 1: Personal Information -->
    <section class="form-step" data-step="1">
      <h2>Personal Information</h2>
      <input name="firstName" placeholder="First Name" required>
      <input name="lastName" placeholder="Last Name" required>
      <input name="email" type="email" placeholder="Email" required>
      <input name="phone" type="tel" placeholder="Phone Number" required>
    </section>
    
    <!-- Step 2: Sensitive Information (MASKED) -->
    <section class="form-step" data-step="2">
      <h2>Identification</h2>
      <input name="ssn" class="pii-mask" placeholder="SSN" 
             pattern="[0-9]{3}-[0-9]{2}-[0-9]{4}">
      <small>🔒 This field is hidden from support agents</small>
      
      <input name="dob" class="pii-mask" type="date" placeholder="Date of Birth">
      <small>🔒 This field is hidden from support agents</small>
    </section>
    
    <!-- Step 3: Financial Information (PARTIALLY MASKED) -->
    <section class="form-step" data-step="3">
      <h2>Financial Information</h2>
      <input name="income" type="number" placeholder="Annual Income">
      <input name="employer" placeholder="Employer Name">
      
      <input name="accountNumber" class="pii-mask" placeholder="Bank Account Number">
      <small>🔒 This field is hidden from support agents</small>
      
      <input name="routingNumber" class="pii-mask" placeholder="Routing Number">
      <small>🔒 This field is hidden from support agents</small>
    </section>
    
    <!-- Step 4: Loan Details -->
    <section class="form-step" data-step="4">
      <h2>Loan Request</h2>
      <input name="loanAmount" type="number" placeholder="Requested Amount">
      <select name="loanPurpose">
        <option value="">Select Purpose</option>
        <option value="home">Home Purchase</option>
        <option value="auto">Auto Purchase</option>
        <option value="personal">Personal</option>
      </select>
    </section>
  </form>
  
  <div id="help-widget" style="display:none;">
    <p>Share this PIN with your support agent:</p>
    <div id="pin-code"></div>
    <button id="end-session">End Assistance</button>
  </div>
  
  <script>
    let sessionRef = null;
    let currentStep = 1;
    
    const settings = {
      allowAgentAnnotation: true,     // Agent can highlight fields
      allowCustomerAnnotation: false,
      piiMask: {
        maskType: "custom_input",
        maskCssSelectors: ".pii-mask"  // Hide sensitive fields
      }
    };
    
    ZoomCobrowseSDK.init(settings, function({ success, session, error }) {
      if (success) {
        sessionRef = session;
        
        session.on("pincode_updated", (payload) => {
          document.getElementById("pin-code").innerText = payload.pincode;
          document.getElementById("help-widget").style.display = "block";
          
          // Optional: Auto-dial support or show phone number
          showSupportContact(payload.pincode);
        });
        
        session.on("agent_joined", () => {
          showBanner("Support agent is now helping you");
          trackEvent("form_assistance_started");
        });
        
        session.on("agent_left", () => {
          showBanner("Support agent has left");
          trackEvent("form_assistance_ended");
        });
      }
    });
    
    // Help button handler
    document.getElementById("help-btn").addEventListener("click", async () => {
      const response = await fetch("/api/form-assistance-token", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 1,
          formType: "loan_application",
          currentStep: currentStep,
          userId: getOrCreateUserId()
        })
      });
      
      const { token } = await response.json();
      sessionRef.start({ sdkToken: token });
      
      // Track that user requested help
      trackEvent("form_help_requested", {
        formType: "loan_application",
        step: currentStep
      });
    });
    
    // End session handler
    document.getElementById("end-session").addEventListener("click", () => {
      if (sessionRef) {
        sessionRef.end();
        document.getElementById("help-widget").style.display = "none";
      }
    });
    
    // Track form completion
    document.getElementById("loan-application").addEventListener("submit", (e) => {
      e.preventDefault();
      
      trackEvent("form_completed", {
        hadAssistance: sessionRef !== null,
        steps: currentStep
      });
      
      submitForm();
    });
  </script>
</body>
</html>
```

## Key Features

### Progressive Privacy Masking

Mask fields based on sensitivity level:

```javascript
// Tier 1: Fully masked (never visible to agent)
// - SSN, passwords, credit cards
const tier1Fields = ".pii-mask, [data-privacy='full']";

// Tier 2: Masked by default, can be unmasked with consent
// - Bank account numbers, tax IDs
const tier2Fields = "[data-privacy='optional']";

const settings = {
  piiMask: {
    maskType: "custom_input",
    maskCssSelectors: tier1Fields,
  }
};
```

### Smart Annotation Guidance

Agent can highlight and guide:

```html
<!-- Agent's view shows annotations -->
<style>
  /* Agent's annotation appears on customer's screen */
  .agent-highlight {
    border: 2px solid #0e72ed;
    box-shadow: 0 0 8px rgba(14, 114, 237, 0.6);
  }
</style>
```

### Real-Time Validation Assistance

Agent sees validation errors in real-time:

```javascript
// Show validation status to agent
form.addEventListener("blur", (e) => {
  if (e.target.validity.valid) {
    e.target.classList.add("valid");
  } else {
    e.target.classList.add("invalid");
    // Agent can see this and provide guidance
  }
}, true);
```

## Workflow Example

### Multi-Step Form Assistance

```
CUSTOMER                           AGENT
   │                                 │
   │  1. Opens loan application      │
   │     (Step 1 of 4)               │
   │                                 │
   │  2. Confused at Step 2          │
   │  Clicks "Need Help?"            │
   ├────────► Request Help           │
   │          (PIN: 123456)          │
   │                                 │
   │  3. Calls support               │
   │     "I need help with           │
   │      loan application"          │
   │                                 │
   │                                 │  4. Agent opens case
   │                                 │     Enters PIN: 123456
   │                                 │
   │  ◄─────── Agent Joined ─────────┤
   │                                 │
   │  5. Agent sees form (Step 2)    │
   │     Masked fields: SSN, DOB     │
   │     Visible: Everything else    │
   │                                 │
   │                                 │  6. Agent uses pen tool
   │  ◄────── Highlight field ───────┤     Highlights "SSN"
   │                                 │     Says: "Enter your SSN"
   │                                 │
   │  7. Enters SSN                  │
   │     (Agent sees: ***-**-****)   │
   │                                 │
   │                                 │  8. Agent highlights next
   │  ◄────── Highlight DOB ─────────┤     "Now your date of birth"
   │                                 │
   │  9. Completes Step 2            │
   │     Moves to Step 3             │
   │                                 │
   │  10. Finishes form              │
   │  ─────► Form Submitted ─────────►
   │                                 │
   │  11. Thanks agent               │
   │  ◄────── Session Ends ──────────┤
```

## Privacy Protection Patterns

### Pattern 1: Full Masking (Recommended)

```javascript
// All sensitive fields completely hidden
const settings = {
  piiMask: {
    maskType: "custom_input",
    maskCssSelectors: ".pii-mask, .sensitive, [data-private]"
  }
};
```

**Use for**: SSN, passwords, credit cards, medical records

### Pattern 2: Partial Masking

```javascript
// Show last 4 digits (not natively supported, requires custom implementation)
function partialMask(value) {
  return '*'.repeat(value.length - 4) + value.slice(-4);
}
```

**Use for**: Phone numbers (show area code), account numbers

### Pattern 3: Contextual Masking

```javascript
// Mask based on form section
function updateMasking(stepNumber) {
  const maskingRules = {
    1: ".none",              // No masking on basic info
    2: ".ssn, .dob",         // Mask ID fields
    3: ".account, .routing", // Mask financial fields
    4: ".none"               // No masking on loan details
  };
  
  // Update SDK settings dynamically
  // Note: Requires re-initialization in current SDK version
}
```

## Analytics and Tracking

### Measure Assistance Effectiveness

```javascript
// Track form completion with/without assistance
const metrics = {
  formType: "loan_application",
  assistanceRequested: true,
  assistanceDuration: 420, // seconds
  stepWhereHelpRequested: 2,
  completionRate: 1,       // 1 = completed, 0 = abandoned
  timeToComplete: 1200,    // seconds
  fieldsModified: 18,
  validationErrors: 2
};

analytics.track("form_completion", metrics);
```

### Key Metrics to Track

1. **Form Abandonment Rate**
   - Before assistance: 35%
   - With assistance: 8%
   - **73% improvement**

2. **Time to Complete**
   - Without assistance: 15 min avg
   - With assistance: 8 min avg
   - **47% faster**

3. **Error Rate**
   - Without assistance: 3.2 errors/form
   - With assistance: 0.8 errors/form
   - **75% fewer errors**

4. **Customer Satisfaction**
   - CSAT score: 4.7/5
   - NPS: +68

## Integration Examples

### Salesforce Integration

```javascript
// Log form assistance session to Salesforce
async function logFormAssistance(leadId, sessionData) {
  await salesforce.leads.update(leadId, {
    Form_Assistance_Date__c: new Date(),
    Assistance_Duration__c: sessionData.duration,
    Form_Completed__c: sessionData.completed,
    Agent_Id__c: sessionData.agentId
  });
}
```

### HubSpot Integration

```javascript
// Create activity for form assistance
await hubspot.contacts.createActivity(contactId, {
  type: "cobrowse_assistance",
  timestamp: Date.now(),
  properties: {
    form_type: "loan_application",
    duration: sessionDuration,
    completed: formCompleted
  }
});
```

## Best Practices

### 1. Clear Help Triggers

Place help buttons strategically:
- Top of form (always visible)
- Beginning of each complex section
- Near confusing field labels

### 2. Privacy First

- Mask by default, unmask only if absolutely necessary
- Show clear indicators when fields are masked
- Get consent before starting session

### 3. Progress Preservation

```javascript
// Save form state before assistance
function saveFormState() {
  const formData = new FormData(document.getElementById("loan-application"));
  localStorage.setItem("form_draft", JSON.stringify(Object.fromEntries(formData)));
}

// Restore on page reload
function restoreFormState() {
  const saved = localStorage.getItem("form_draft");
  if (saved) {
    const data = JSON.parse(saved);
    Object.entries(data).forEach(([name, value]) => {
      const field = document.querySelector(`[name="${name}"]`);
      if (field) field.value = value;
    });
  }
}
```

### 4. Agent Training

Train agents on:
- Which fields are masked vs visible
- How to use annotation tools effectively
- When to suggest breaks for complex forms
- Privacy compliance requirements

## Common Challenges & Solutions

**Challenge**: Customer refreshes page during assistance  
**Solution**: Implement auto-reconnection (see [Auto-Reconnection Guide](../../cobrowse-sdk/examples/auto-reconnection.md))

**Challenge**: Agent can't see validation errors  
**Solution**: Add visual indicators that aren't masked:
```javascript
field.parentElement.classList.add("has-error");
```

**Challenge**: Multi-page forms lose session  
**Solution**: Use session persistence across page navigation:
```javascript
const settings = {
  multiTabSessionPersistence: {
    enable: true
  }
};
```

## Cost-Benefit Analysis

### Costs
- **Zoom SDK**: ~$0.05 per assistance minute
- **Development**: 2-3 weeks integration
- **Agent Training**: 4 hours per agent

### Benefits
- **Reduced Abandonment**: 35% → 8% = 27% more conversions
- **Faster Completion**: 15 min → 8 min = 47% time saved
- **Fewer Errors**: 75% reduction in submission errors
- **Higher CSAT**: 4.7/5 satisfaction score

**ROI Example** (1000 forms/month):
- Before: 650 completed (35% abandoned)
- After: 920 completed (8% abandoned)
- Additional conversions: 270/month
- Avg value/conversion: $50
- Additional revenue: $13,500/month
- SDK cost: ~$500/month
- **Net benefit: $13,000/month**

## Related Resources

- [Zoom Cobrowse SDK](../../cobrowse-sdk/SKILL.md)
- [Customer Support Co-Browsing](customer-support-cobrowsing.md)
- [Privacy Masking Example](../../cobrowse-sdk/examples/privacy-masking.md)
- [Session Events Reference](../../cobrowse-sdk/references/session-events.md)
- [Get Started Guide](../../cobrowse-sdk/get-started.md)

## Next Steps

1. **Identify high-abandon forms** in your application
2. **Review privacy requirements** for your industry
3. **Set up auth server** using [JWT Authentication](../../cobrowse-sdk/concepts/jwt-authentication.md)
4. **Integrate customer SDK** using [Customer Integration](../../cobrowse-sdk/examples/customer-integration.md)
5. **Train support agents** on co-browsing and privacy controls
6. **Measure results** and iterate based on analytics
````

</details>
