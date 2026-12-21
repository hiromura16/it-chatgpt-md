# Pythonの処理　validate_asm.py

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/instrument-data-to-allotrope/scripts/validate_asm.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/instrument-data-to-allotrope/scripts/validate_asm.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `3行`　ASM 出力検証スクリプト
- `5行`　ASM JSON 出力を一般的な問題に対して検証します。
- `6行`　- 間違った技術の選択
- `7行`　- 含浸フィールド名(スペース分離)
- `8行`　- 統計文書の欠損
- `9行`　- 誤った単位
- `10行`　- 必須フィールドを欠く
- `11行`　- 計算されたデータのトレーサビリティを欠損
- `12行`　- 不適切に固定されたネスト文書(サンプル文書、デバイス管理など)
- `14行`　検証ルール:
- `15行`　基づいて: アヨート アスムの指定(2024)年12月
- `16行`　最近更新: 2026-01-07
- `19行`　Note: 未知の技術/ユニットは、WARNINGS(エラーなし)を生成して新しい機能を可能にします。
- `20行`　Allotrope仕様に加えて、有効なデータをブロックするのを防ぐ
- `21行`　オールトロープの基礎が新しい技術やユニットを追加するとき。
- `35行`　検証メタデータ
- `41行`　有効な ASM テクニックは 1 つからすべて https://gitlab.com/allotrope-public/asm/-/tree/main/json-schemas/adm
- `75行`　"liquid-handler" の # 液体ハンドラのサポートに追加
- `110行`　特定の技術を示す楽器のキーワード
- `135行`　「振動細胞」、
- `136行`　「セルカウント」
- `140行`　「細胞密度」、
- `147行`　「メルトカーブ」
- `149行`　「サイクルしきい値」
- `155行`　「プレートリーダー」
- `162行`　「保持時間」,
- `167行`　「流細胞測定」: [「ファクシミリ」、「流細胞測定」、「散乱」、「沈黙」、「シトメーター」]、
- `168行`　「質量分析」: ["m/z", "mass spec", "ms/ms", "lcms", "maldi"],
- `171行`　「absorbance」: [「absorbance」、 「光学密度」、「od600」]、
- `172行`　"ph": ["ph=""、"ph" 測定"]、
- `175行`　「バランス」: [「バランス」「太り」「質量測定」]、
- `176行`　「nmr」: [「nmr」、 「核磁気共鳴」]、
- `177行`　"ftir": ["ftir", "infrared", "ir スペクトラム"],
- `178行`　「raman」: [「ラマン」「ラマン分光」]、
- `181行`　「液体ハンドラ」
- `184行`　「トランスファーの容積」,
- `185行`　「液体処理」
- `189行`　一般的に計算されたデータドキュメントでは、測定文書ではなく、
- `191行`　「dna整合番号」
- `192行`　「rna整合番号」
- `198行`　標準的なカーブから得られる「集中」 #
- `199行`　「総数」
- `200行`　「平均サイズ」、
- `201行`　「モラリティ」 # 集中から計算されるとき
- `202行`　「相対的な量」、
- `203行`　「折る変化」
- `204行`　「変化の係数」
- `208行`　ネセド・ドキュメントの戦略定義
- `211行`　'sample ドキュメント' (スペースまたはハイフン区切って) の中にいる必要があるフィールド
- `213行`　コアサンプル識別
- `214行`　"sample 識別子"
- `216行`　「written name」の名称
- `218行`　"batch IDr" は、
- `220行`　「サンプルロールタイプ」
- `223行`　位置フィールド(ほとんどのテクニックのサンプル文書にする必要があります)
- `224行`　「位置識別子」
- `226行`　「位置識別子の井戸」
- `228行`　「ウェルプレート識別子」
- `230行`　液体ハンドラ固有の - ソース/宛先ペア
- `231行`　「場所識別子をソース」
- `233行`　「宛先位置識別子」,
- `235行`　「よくプレート識別子をソース」
- `237行`　「宛先井戸プレート識別子」,
- `239行`　「位置情報識別子をよく供給する」
- `241行`　"宛先の井戸位置識別子",
- `245行`　「デバイス管理集計文書」 -> 'device control document' の内部にあるべきフィールド
- `247行`　一般的なデバイス制御
- `248行`　「デバイスタイプ」
- `250行`　「デテクター波長設定」
- `252行`　「部品温度」,
- `254行`　「サンプルボリューム設定」
- `256行`　「流量」,
- `258行`　「時間の設定を延長して下さい」
- `260行`　「デテクターゲイン設定」
- `262行`　「照明設定」
- `264行`　液体ハンドラの特定
- `265行`　「液状処理技術」
- `267行`　「液状処理技術」
- `269行`　「乾燥液処理技術」
- `273行`　「カスタム情報文書」にあるべきフィールド(ベンダー固有の)
- `275行`　液体ハンドラの特定
- `278行`　「ラボウェア名をソース」
- `280行`　「宛先ラボウェア名」
- `282行`　「デッキ位置」
- `286行`　一般的に誤って平らになるフィールド(一般的なチェックのためのスーパーセット)
- `288行`　サンプル関連(多くの場合、測定に直接入れる)
- `289行`　"sample 識別子"
- `291行`　「サンプルバーコード」
- `293行`　「ウェルインデックス」
- `295行`　「位置識別子」
- `297行`　装置制御関連(多くの場合、測定に直接入れる)
- `298行`　"probe 識別子",
- `300行`　"device identifier", # デバイス制御のドキュメントにあるべき場合、測定しない
- `302行`　デバイス制御における「技術」、 # は「液体処理技術」であるべき
- `303行`　「トランスファータイプ」は、# は異なる構造をする必要があります
- `307行`　標準的な ASM の単位
- `329行`　標準サンプルロールタイプ
- `331行`　「標準的なサンプル ロール」,
- `332行`　「ブランクロール」
- `333行`　「サンプルロールの制御」
- `334行`　「未知のサンプルロール」
- `335行`　「参照サンプルの役割」
- `336行`　「校正サンプルの役割」
- `339行`　標準的な統計的な datum ロール
- `341行`　「メディアの役割」
- `342行`　「演算平均の役割」
- `343行`　「バリエーションロールの係数」
- `344行`　「標準偏差ロール」
- `345行`　「標準エラーロール」
- `346行`　「有形算術平均の役割」
- `347行`　「標準偏差の決定」
- `348行`　「最小値の役割」
- `349行`　「最大値の役割」
- `354行`　「検証結果の保持者」
- `376行`　print(「ASM の検証レポート」)
- `379行`　プリントメトリック
- `385行`　印刷情報
- `389行`　印刷警告
- `393行`　エラーをプリントする
- `401行`　print(f"{len(self.warnings)} 警告を渡す)
- `403行`　print(「パスワードなし」)
- `412行`　「有効なマニフェストのチェック」
- `413行`　もし "$asm.manifest" が asm でない場合:
- `419行`　マニフェストで「allotrope.org」の場合:
- `422行`　result.add_warning (f"標準マニフェストURL:{manifest}")
- `424行`　マニフェストまたはマニフェストの「コンテキスト」で「単語」の場合:
- `425行`　result.add_info(「アニフェスト:語彙/文」のオブジェクト形式)
- `427行`　result.add_warning(「仮説や文脈が見つからないマニフェストオブジェクト」)
- `431行`　「ASM構造から技術を検知する」
- `432行`　レベルキーのテクニックをチェック
- `434行`　キー == "$asm.manifest" の場合:
- `436行`　集計文書キーから抽出技術名
- `437行`　「液体ハンドラの総計文書」と「液状ハンドラーアグレゲート文書」の両方を処理します。
- `439行`　ドキュメントを「集計」するならkey_normalized :
- `440行`　テクニック = key_normalized.replace(「集計文書」、 ".strip())
- `447行`　「「バリデート技術選択」」
- `452行`　テクニック == "unknown" の場合:
- `453行`　result.add_warning(ASM構造の検出は禁止)
- `456行`　result.add_info (f" 検出技術: {technique}")
- `458行`　既知のリストにある技術が確認 (ソフト検証)
- `462行`　f"未知のテクニック '{technique}' は既知のリスト ( { VALIDATION_RULES_DATE } ) ではありません。 "
- `463行`　f「このことは、新しいアオトロペ追加になるかもしれません。 で検証します: { SCHEMA_SOURCE }」
- `466行`　コンテンツに適している技術が適切かどうかチェック
- `471行`　match = キーワードの合計(1 kw のキーワードで kw が content_lower )
- `473行`　tech != の場合には、.replace(", "-"):
- `479行`　f"Content は '{ suggested_technique }' を示唆していますが、 ASM は '{technique}' を使用します。
- `480行`　「正しい技術選択を検証する」
- `485行`　「「適切な空間分離型ネーミング(ハイフンではなく)」をチェック」
- `486行`　ASM フィールド名のように見えるすべてのキーを見つける
- `487行`　ASMのハイフンキーは、通常間違っています(スペース分離される必要があります)
- `490行`　ASM フィールド (URL ではなく、マニフェスト) の可能性のあるフィルタ
- `493行`　キーまたはキーの「マニフェスト」で「http」の場合:
- `495行`　既知のハイフンキーがOK
- `496行`　[「データソース識別子」のキーの場合、"data-source-feature" は、次のようにします。
- `503行`　f" フィールド名を隠す (ASM はスペースを使用する): {unique}"
- `504行`　+ len(set( asm_hyphenated)) の場合の ("... と more" ) > 10 は ""
- `506行`　result.add_info(「Tip:'sample識別子' を'sample-identifier' ではなく使用」)
- `510行`　「ASMにおける計測文書のカウント」
- `511行`　測定文書パターンのカウント発生
- `512行`　count = len(re.findall(r') 測定識別子:', content_str )
- `519行`　「「日付測定文書」」」
- `524行`　result.add_warning(測定文書が見つからない場合)
- `526行`　result.add_info (f"測定値:{count}")
- `530行`　「有効なサンプルロールのチェック」
- `533行`　ロール = re.findall(r'sample role type":\s*"([^"]+)", content_str )
- `536行`　unknown_roles = r が r でなければ set(roles) の r の r を r に r が r で r を r に r しないと VALID_SAMPLE_ROLES ]
- `539行`　f「未知のサンプルロールが既知のリストではない ({ VALIDATION_RULES_DATE }]) { unknown_roles }」
- `540行`　f" は、Spec バージョン { 以降に追加された、Allotrope の有効なロールが有効である可能性があります。 ASM_SPEC_VERSION }. "
- `541行`　で確認する: { SCHEMA_SOURCE }
- `546行`　「「予想される統計文書のチェック」」
- `550行`　「統計集約文書」に content_str.lower ()
- `551行`　またはcontent_strの「統計アグレゲート文書」
- `556行`　統計は、マルチアナリントプロファイリングに必要な
- `557行`　テクニックまたはcontent_str.lowerの「マルチプレックス」で「マルチアナリント」の場合():
- `560行`　" 統計集計文書が見つかりません - ビーズベースのアッセイには"
- `561行`　「メディア、平均、CV、アナリストごとのデベロッパー」
- `564行`　result.add_info(「統計文書:現在」)
- `568行`　「有効な単位のチェック」
- `569行`　ユニットの全ての値を検索
- `572行`　一般的なケース感度の問題をチェック
- `575行`　["rfu", "mfi" の unit.lower() で、 ["RFU", "MFI" にユニットがない場合:
- `576行`　case_issues.append (f"{unit} (上方へ)"))
- `577行`　elifユニット(["ul", "uL", "μl"), ユニット != "μL":
- `578行`　case_issues.append (f"{unit} (μL になる)"))
- `581行`　result.add_warning (f"非標準ユニットの資本化: { case_issues }")
- `583行`　ソフト検証:既知のユニットリストからチェック
- `590行`　ケースの問題があるユニットをスキップ(上記に報告)
- `596行`　f「未知のユニットが知られていないリスト({ VALIDATION_RULES_DATE}) { unknown_units }」
- `597行`　f" は、Spec バージョン { 以降に追加された、有効な Allotrope ユニットが追加される可能性があります。 ASM_SPEC_VERSION }. "
- `598行`　で確認する: { SCHEMA_SOURCE }
- `603行`　「必須メタデータ項目の確認」
- `605行`　(「デバイスシステム文書」「機器シリアル番号」)、
- `606行`　(「データシステム文書」「ソフトウェア名」)、
- `607行`　(「データシステム文書」「ソフトウェア版」)、
- `613行`　フィールドにない content_str.lower ()
- `614行`　と field.replace(", "-") は content_str ではなく
- `619行`　result.add_warning (f"おすすめメタデータ:{missing}")
- `623行`　「計算されたデータが適切なトレーサビリティを「チェック」」」」
- `627行`　content_lowerの「計算されたデータ文書」
- `628行`　または content_str の "calculated-data-document" で
- `631行`　「データソースの集計文書」 content_lower
- `632行`　またはcontent_strの「データソースアグレゲート文書」
- `639行`　result.add_info(計算されたデータ文書:現在)
- `642行`　「データソース・アグレゲート・ドキュメントなしで見つかったデータの計算 -」
- `643行`　「監査・規制遵守のために、トレーサビリティが必要」
- `646行`　result.add_info(データソースのトレーサビリティ:現在)
- `648行`　測定文書に誤って配置される可能性のある計算されたフィールドをチェックする
- `651行`　フィールドが測定文書のコンテキストで表示されているかどうかチェックしますが、計算されたデータでは表示されない
- `654行`　フィールドが計算されていない場合、データドキュメントは置換されません。
- `660行`　f「計算されたデータ文書に求められるべき課題:{misplaced[:5]}」
- `661行`　+ (f)... と {len(misplaced)-5} 以上" もし len(misplaced) > 5 他 "")
- `666行`　「「組織がトレーサビリティのユニークな識別子を持っている」」
- `667行`　異なる識別子の型をカウントする
- `669行`　re.findall(r'"測定識別子":\s*"[^"]+", content_str )
- `677行`　re.findall(r' の「計算されたデータ識別子」:\s*"[^"]+", content_str )
- `698行`　「トレーサビリティに必要な測定識別子が無かった」
- `701行`　データを計算したが、データソース識別子がないと、問題
- `704行`　f"Found { calculated_ids } はデータエントリを計算するが、データソース識別子なし - "
- `705行`　「計算された値がソースを参照すべき」
- `710行`　新機能: ネセド・ドキュメントの戦略的評価
- `718行`　フィールドが正しい文書で適切にネストされることを検証します。
- `720行`　次のような一般的な間違いをチェックします。
- `721行`　- サンプルフィールドは、'sample document' ではなく測定に直接フラットにしました
- `722行`　- デバイス管理フィールドは「デバイス制御総計文書」ではなくフラットに
- `723行`　- カスタム/ベンダーフィールドは「カスタム情報文書」で包まれていません
- `727行`　適切なネストされた文書が存在するかどうかチェック
- `729行`　'"sample document"' in content_lower or 'sample-document" の content_str
- `732行`　'"デバイス制御総計文書"で content_lower
- `733行`　または「デバイス制御アグレゲート文書」のcontent_str
- `736行`　'"カスタム情報文書"' に content_lower
- `737行`　または「カスタム情報ドキュメント」のcontent_str
- `744行`　フィールドの場所をチェックするASMをパース
- `745行`　def find_flattened_fields_in_measurements (obj, path=") の定義:
- `746行`　「測定文書に直接表示されるフィールドを再帰的に見つける」
- `750行`　測定文書の内部にあるかどうかチェック
- `752行`　path.lower() または "測定ドキュメント" の "測定文書" をパスで指定します。
- `755行`　path.lower() または "sample-document" のパスで "sample document" を "sample-document" に指定します。
- `758行`　path.lower() または "device-control" のパスで「device control」
- `761行`　path.lower() または "custom-information" のパスで「カスタム情報」
- `768行`　このキーがネストされるかどうかチェックしますが、ネストされていないかどうかはチェックしません。
- `771行`　f.lower().replace("-", ") の f で SAMPLE_DOCUMENT_FIELDS
- `777行`　f.lower().replace("-", ") の f で DEVICE_CONTROL_FIELDS
- `783行`　f.lower().replace("-", ") の f で CUSTOM_INFO_FIELDS
- `807行`　レポートの問題
- `810行`　f「サンプル文書」でネストされるべきFieldsは、測定に平らにされます。
- `819行`　「Tip: 各測定中の「サンプル文書」オブジェクトのサンプルフィールドをラップする」
- `824行`　f「デバイス制御集計文書」でネストされるべきFieldsは平らに: "
- `833行`　「ヒント:デバイス管理の集計文書のラップデバイス制御フィールド」→「デバイス管理文書」
- `838行`　f「顧客情報文書」にあるべきベンダー固有のフィールド: "
- `852行`　液体ハンドラ ASM 文書の特定検証
- `854行`　チェック:
- `855行`　- 適切な転送ペアリング(吸引+分配=1測定)
- `856行`　- ソース/宛先フィールドペア
- `857行`　- 単一の容積の代りに吸引の容積+の移動の容積
- `861行`　液体ハンドラのテクニックのみを実行
- `862行`　テクニック.lower() ではなく、メソッドで "liquid" がなければ、
- `863行`　また、液体ハンドラインジケータのコンテンツをチェック
- `866行`　kw で content_lower
- `867行`　["aspirate", "dispense", "liquid ハンドラ", "biomek"] の kw の場合
- `871行`　result.add_info(「液体ハンドラ固有の検証...」)
- `875行`　適切な容積の分野構造を点検して下さい
- `877行`　content_lower または「呼吸器」の「呼吸量」 content_str
- `880行`　content_lower または「トランスファーボリューム」の content_str で
- `883行`　'"volume" の content_str
- `884行`　とない has_aspiration_volume
- `885行`　とない has_transfer_volume
- `890行`　"quid ハンドラ ASM は、単一の 'volume' フィールドを使用する -"
- `891行`　「「吸引量」と「移動体積」をフルトランスファーしたコンサイダー
- `895行`　result.add_info(原発:プロパー吸引/トランスファーボリューム構造)
- `897行`　ソース/宛先ペアのチェック
- `899行`　「ソースの場所」で content_lower または「ソースロケーション」 content_str
- `901行`　「目的地の場所」で content_lower または "宛先位置" の content_str
- `905行`　content_lower または「トランスファータイプ」の content_str で
- `910行`　「Found 'transfer type' フィールド (別のレコードとしてアスピレート/分配) -」
- `911行`　「プロパ ASM は、ソース位置識別子と単一測定の source→destination をペアリング」
- `912行`　"and'destination 位置識別子"
- `915行`　「Tip:プローブ番号による空気吸引+分散操作を1つの転送測定に」
- `919行`　result.add_info(出典/宛先:プロパー対移動構造)
- `921行`　ラボウェア名フィールドのカスタム情報ドキュメントをチェック
- `923行`　「ラボウェア名」を社内で紹介 content_lower
- `924行`　または "destination labware name" の項目 content_lower
- `929行`　「実験名:現在(カスタム情報文書に要する)」
- `940行`　「ASMを参照する」の比較
- `941行`　result.add_info(参考ASMと比べる)
- `943行`　テクニックを比較する
- `947行`　なら gen_tech.replace("-", ") != ref_tech.replace ("-", ":
- `949行`　f「技術不一致: 生成された '{ gen_tech }' 対参照 '{ ref_tech }'」
- `952行`　測定回数を比較する
- `962行`　f"Missing {diff} 測定値:生成{ gen_count }と参照 { ref_count }
- `966行`　f"Extra {-diff} 測定値: 生成された { gen_count } と参照 { ref_count }
- `969行`　サンプルロールを比較する
- `975行`　result.add_warning (f"参照からサンプルの役割をissing: { missing_roles }")
- `977行`　ネストされた文書の存在を比較する
- `978行`　ref_has_sample_doc = '"サンプル文書" で ref_content.lower ()
- `980行`　'"sample document"' in content_str.lower () または 'sample-document' in content_str
- `985行`　「参照に「サンプル文書」が生成されるが、ASMは生成されていない - フィールドは誤って平らになる可能性があります」
- `989行`　'"device control 集計文書" に ref_content.lower ()
- `992行`　'"device control 集計文書" に content_str.lower ()
- `993行`　または「デバイス制御アグレゲート文書」のcontent_str
- `998行`　「デバイス管理の集計文書」が作成されているが、生成された ASM は存在しない」
- `1001行`　ref_has_custom_info = '"カスタム情報文書" で ref_content.lower ()
- `1003行`　'[カスタム情報文書]' に content_str.lower ()
- `1004行`　または「カスタム情報ドキュメント」のcontent_str
- `1009行`　「ベンダーフィールドに「カスタム情報文書」が記載されていますが、ASM が生成されていない」
- `1017行`　ASM JSON ファイルを検証します。
- `1020行`　filepath: ASM JSONファイルへのパス
- `1021行`　reference_path : 比較対象ASMを参照するためのオプションパス
- `1022行`　厳格: True なら、警告をエラーとして扱います
- `1025行`　エラー、警告、メトリックによる検証結果
- `1029行`　ASMファイルを読み込む
- `1031行`　と open(filepath, "r", encoding="utf-8") を f として指定します。
- `1035行`　result.add_error (f"無効なJSON:{e}")
- `1038行`　result.add_error (f"ファイルが見つかりません:{filepath}")
- `1043行`　検証を実行
- `1055行`　NEW: ネストされた文書構造の検証
- `1059行`　提供したかどうかの参照と比較して下さい
- `1062行`　open( reference_path , "r", encoding="utf-8") を f として指定します。
- `1067行`　result.add_warning (f"参照ファイルを読み込むことができません:{e}")
- `1069行`　厳密なモードでは、警告をエラーに変換します
- `1071行`　result.errors.extend(w.replace("WARNING", "ERROR") は w の result.warnings で動作します)
- `1078行`　パーサ = argparse.ArgumentParser(description="Validate ASM JSON出力")
- `1079行`　parser.add_argument(「入力」、ヘルプ="ASM JSON ファイルを検証する)
- `1080行`　parser.add_argument(「--reference」、 "-r"、ヘルプ="比較のための参照ASMファイル")
- `1082行`　"-strict-"、"-s"、 action=" store_true"、help="Treat 警告をエラーとして"
- `1084行`　parser.add_argument(--quiet, "-q", action=" store_true", help="のみエラーを表示)
- `1098行`　sys.exit(0 なら result.is_valid () は他の1)

---

## 原文

````text
#!/usr/bin/env python3
"""
ASM Output Validation Script

Validates ASM JSON output against common issues:
- Wrong technique selection
- Hyphenated field names (should be space-separated)
- Missing statistics documents
- Incorrect units
- Missing required fields
- Missing calculated data traceability
- Improperly flattened nested documents (sample document, device control, etc.)

Validation Rules:
    Based on: Allotrope ASM specification (December 2024)
    Last Updated: 2026-01-07
    Source: https://gitlab.com/allotrope-public/asm/-/tree/main/json-schemas/adm

Note: Unknown techniques/units generate WARNINGS (not errors) to allow for new
additions to the Allotrope specification. This prevents blocking valid data
when the Allotrope foundation adds new techniques or units.

Usage:
    python validate_asm.py output.json
    python validate_asm.py output.json --reference reference.json
    python validate_asm.py output.json --strict
"""

import json
import re
import sys
import argparse
from typing import Dict, List, Tuple, Any, Optional

# Validation metadata
ASM_SPEC_VERSION = "2024-12"
VALIDATION_RULES_DATE = "2026-01-07"
SCHEMA_SOURCE = "https://gitlab.com/allotrope-public/asm"


# All valid ASM techniques from https://gitlab.com/allotrope-public/asm/-/tree/main/json-schemas/adm
VALID_TECHNIQUES = [
    "absorbance",
    "automated-reactors",
    "balance",
    "bga",
    "binding-affinity",
    "bulk-density",
    "cell-counting",
    "cell-culture-analyzer",
    "chromatography",
    "code-reader",
    "conductance",
    "conductivity",
    "disintegration",
    "dsc",
    "dvs",
    "electronic-lab-notebook",
    "electronic-spectrometry",
    "electrophoresis",
    "flow-cytometry",
    "fluorescence",
    "foam-height",
    "foam-qualification",
    "fplc",
    "ftir",
    "gas-chromatography",
    "gc-ms",
    "gloss",
    "hot-tack",
    "impedance",
    "lc-ms",
    "light-obscuration",
    "liquid-chromatography",
    "liquid-handler",  # Added for liquid handler support
    "loss-on-drying",
    "luminescence",
    "mass-spectrometry",
    "metabolite-analyzer",
    "multi-analyte-profiling",
    "nephelometry",
    "nmr",
    "optical-imaging",
    "optical-microscopy",
    "osmolality",
    "oven-kf",
    "pcr",
    "ph",
    "plate-reader",
    "pressure-monitoring",
    "psd",
    "pumping",
    "raman",
    "rheometry",
    "sem",
    "solution-analyzer",
    "specific-rotation",
    "spectrophotometry",
    "stirring",
    "surface-area-analysis",
    "tablet-hardness",
    "temperature-monitoring",
    "tensile-test",
    "thermogravimetric-analysis",
    "titration",
    "ultraviolet-absorbance",
    "x-ray-powder-diffraction",
]

# Instrument keywords that indicate specific techniques
TECHNIQUE_INDICATORS = {
    "multi-analyte-profiling": [
        "bead",
        "luminex",
        "bio-plex",
        "bioplex",
        "multiplex",
        "plex",
        "msd",
        "region",
    ],
    "electrophoresis": [
        "tapestation",
        "bioanalyzer",
        "labchip",
        "fragment",
        "din",
        "rin",
        "gel",
        "capillary",
    ],
    "spectrophotometry": ["nanodrop", "lunatic", "a260", "a280", "wavelength"],
    "cell-counting": [
        "viability",
        "viable cell",
        "cell count",
        "vi-cell",
        "vicell",
        "nucleocounter",
        "cell density",
    ],
    "pcr": [
        "ct",
        "quantstudio",
        "cfx",
        "amplification",
        "melt curve",
        "qpcr",
        "cycle threshold",
    ],
    "plate-reader": [
        "microplate",
        "96-well",
        "384-well",
        "plate reader",
        "envision",
        "spectramax",
    ],
    "liquid-chromatography": [
        "hplc",
        "uplc",
        "retention time",
        "chromatogram",
        "empower",
        "chromeleon",
    ],
    "flow-cytometry": ["facs", "flow cytometry", "scatter", "gating", "cytometer"],
    "mass-spectrometry": ["m/z", "mass spec", "ms/ms", "lcms", "maldi"],
    "fluorescence": ["fluorescence", "excitation", "emission", "fluorimeter"],
    "luminescence": ["luminescence", "bioluminescence", "chemiluminescence"],
    "absorbance": ["absorbance", "optical density", "od600"],
    "ph": ["ph meter", "ph measurement"],
    "osmolality": ["osmolality", "osmometer"],
    "conductivity": ["conductivity", "conductance"],
    "balance": ["balance", "weight", "mass measurement"],
    "nmr": ["nmr", "nuclear magnetic resonance"],
    "ftir": ["ftir", "infrared", "ir spectrum"],
    "raman": ["raman", "raman spectroscopy"],
    "liquid-handler": [
        "biomek",
        "liquid handler",
        "aspirate",
        "dispense",
        "transfer volume",
        "liquid handling",
    ],
}

# Fields that should typically be in calculated-data-document, not measurement-document
SHOULD_BE_CALCULATED = [
    "dna integrity number",
    "rna integrity number",
    "din",
    "rin",
    "viability",
    "260/280",
    "a260/a280",
    "concentration",  # When derived from standard curve
    "percent of total",
    "average size",
    "molarity",  # When calculated from concentration
    "relative quantity",
    "fold change",
    "coefficient of variation",
]

# =============================================================================
# NESTED DOCUMENT STRUCTURE DEFINITIONS
# =============================================================================

# Fields that MUST be inside 'sample document' (space or hyphen separated)
SAMPLE_DOCUMENT_FIELDS = {
    # Core sample identification
    "sample identifier",
    "sample-identifier",
    "written name",
    "written-name",
    "batch identifier",
    "batch-identifier",
    "sample role type",
    "sample-role-type",
    "description",
    # Location fields (should be in sample document for most techniques)
    "location identifier",
    "location-identifier",
    "well location identifier",
    "well-location-identifier",
    "well plate identifier",
    "well-plate-identifier",
    # Liquid handler specific - source/destination pairs
    "source location identifier",
    "source-location-identifier",
    "destination location identifier",
    "destination-location-identifier",
    "source well plate identifier",
    "source-well-plate-identifier",
    "destination well plate identifier",
    "destination-well-plate-identifier",
    "source well location identifier",
    "source-well-location-identifier",
    "destination well location identifier",
    "destination-well-location-identifier",
}

# Fields that MUST be inside 'device control aggregate document' -> 'device control document'
DEVICE_CONTROL_FIELDS = {
    # General device control
    "device type",
    "device-type",
    "detector wavelength setting",
    "detector-wavelength-setting",
    "compartment temperature",
    "compartment-temperature",
    "sample volume setting",
    "sample-volume-setting",
    "flow rate",
    "flow-rate",
    "exposure duration setting",
    "exposure-duration-setting",
    "detector gain setting",
    "detector-gain-setting",
    "illumination setting",
    "illumination-setting",
    # Liquid handler specific
    "liquid handling technique",
    "liquid-handling-technique",
    "source liquid handling technique",
    "source-liquid-handling-technique",
    "destination liquid handling technique",
    "destination-liquid-handling-technique",
}

# Fields that should be in 'custom information document' (vendor-specific)
CUSTOM_INFO_FIELDS = {
    # Liquid handler specific
    "probe",
    "pod",
    "source labware name",
    "source-labware-name",
    "destination labware name",
    "destination-labware-name",
    "deck position",
    "deck-position",
}

# Fields that commonly get incorrectly flattened (superset for general checking)
COMMONLY_FLATTENED_FIELDS = {
    # Sample-related (often incorrectly put directly on measurement)
    "sample identifier",
    "sample-identifier",
    "sample barcode",
    "sample-barcode",
    "well index",
    "well-index",
    "location identifier",
    "location-identifier",
    # Device control related (often incorrectly put directly on measurement)
    "probe identifier",
    "probe-identifier",
    "device identifier",  # When it should be in device control doc, not measurement
    "device-identifier",
    "technique",  # Should be "liquid handling technique" in device control
    "transfer type",  # Should be structured differently
    "transfer-type",
}

# Standard ASM units
VALID_UNITS = {
    "fluorescence": ["RFU", "MFI", "(unitless)"],
    "counts": ["#"],
    "volume": ["μL", "mL", "L", "µL"],
    "concentration": [
        "ng/μL",
        "ng/mL",
        "pg/mL",
        "mg/mL",
        "μg/mL",
        "M",
        "mM",
        "μM",
        "nM",
    ],
    "temperature": ["degC"],
    "unitless": ["(unitless)", "%"],
    "molecular_weight": ["bp", "Da", "kDa"],
    "time": ["s", "min", "h"],
}

# Standard sample role types
VALID_SAMPLE_ROLES = [
    "standard sample role",
    "blank role",
    "control sample role",
    "unknown sample role",
    "reference sample role",
    "calibration sample role",
]

# Standard statistic datum roles
VALID_STATISTIC_ROLES = [
    "median role",
    "arithmetic mean role",
    "coefficient of variation role",
    "standard deviation role",
    "standard error role",
    "trimmed arithmetic mean role",
    "trimmed standard deviation role",
    "minimum value role",
    "maximum value role",
]


class ValidationResult:
    """Container for validation results."""

    def __init__(self):
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.info: List[str] = []
        self.metrics: Dict[str, Any] = {}

    def add_error(self, msg: str):
        self.errors.append(f"ERROR: {msg}")

    def add_warning(self, msg: str):
        self.warnings.append(f"WARNING: {msg}")

    def add_info(self, msg: str):
        self.info.append(f"INFO: {msg}")

    def is_valid(self) -> bool:
        return len(self.errors) == 0

    def print_report(self):
        print("\n" + "=" * 60)
        print("ASM VALIDATION REPORT")
        print("=" * 60)

        # Print metrics
        if self.metrics:
            print("\nMetrics:")
            for key, value in self.metrics.items():
                print(f"   {key}: {value}")

        # Print info
        if self.info:
            print("\n" + "\n".join(self.info))

        # Print warnings
        if self.warnings:
            print("\n" + "\n".join(self.warnings))

        # Print errors
        if self.errors:
            print("\n" + "\n".join(self.errors))

        # Summary
        print("\n" + "-" * 60)
        if self.is_valid():
            if self.warnings:
                print(f"PASSED with {len(self.warnings)} warning(s)")
            else:
                print("PASSED - No issues found")
        else:
            print(
                f"FAILED - {len(self.errors)} error(s), {len(self.warnings)} warning(s)"
            )
        print("=" * 60 + "\n")


def validate_manifest(asm: Dict, result: ValidationResult):
    """Check for valid manifest."""
    if "$asm.manifest" not in asm:
        result.add_error("Missing $asm.manifest")
        return

    manifest = asm["$asm.manifest"]
    if isinstance(manifest, str):
        if "allotrope.org" in manifest:
            result.add_info(f"Manifest: {manifest}")
        else:
            result.add_warning(f"Non-standard manifest URL: {manifest}")
    elif isinstance(manifest, dict):
        if "vocabulary" in manifest or "contexts" in manifest:
            result.add_info("Manifest: Object format with vocabulary/contexts")
        else:
            result.add_warning("Manifest object missing vocabulary or contexts")


def detect_technique(asm: Dict) -> Tuple[str, float]:
    """Detect technique from ASM structure."""
    # Check for technique in top-level keys
    for key in asm.keys():
        if key == "$asm.manifest":
            continue
        # Extract technique name from aggregate document key
        # Handle both "liquid handler aggregate document" and "liquid-handler-aggregate-document"
        key_normalized = key.lower().replace("-", " ")
        if "aggregate document" in key_normalized:
            technique = key_normalized.replace(" aggregate document", "").strip()
            return technique, 100.0

    return "unknown", 0.0


def validate_technique(asm: Dict, result: ValidationResult, content_str: str):
    """Validate technique selection."""
    technique, confidence = detect_technique(asm)
    result.metrics["technique"] = technique
    result.metrics["technique_confidence"] = confidence

    if technique == "unknown":
        result.add_warning("Could not detect technique from ASM structure")
        return

    result.add_info(f"Detected technique: {technique}")

    # Check if technique is in known list (soft validation)
    technique_normalized = technique.replace(" ", "-")
    if technique_normalized not in VALID_TECHNIQUES:
        result.add_warning(
            f"Unknown technique '{technique}' not in known list (as of {VALIDATION_RULES_DATE}). "
            f"This may be a new Allotrope addition. Verify at: {SCHEMA_SOURCE}"
        )

    # Check if technique seems appropriate for content
    content_lower = content_str.lower()
    suggested_technique = None

    for tech, keywords in TECHNIQUE_INDICATORS.items():
        matches = sum(1 for kw in keywords if kw in content_lower)
        if matches >= 2:  # Multiple keyword matches
            if tech != technique.replace(" ", "-"):
                suggested_technique = tech
                break

    if suggested_technique:
        result.add_warning(
            f"Content suggests '{suggested_technique}' but ASM uses '{technique}' - "
            "verify correct technique selection"
        )


def validate_naming_conventions(content_str: str, result: ValidationResult):
    """Check for proper space-separated naming (not hyphens)."""
    # Find all keys that look like ASM field names
    # Hyphenated keys in ASM are typically wrong (should be space-separated)
    hyphenated_keys = re.findall(r'"([a-z]+-[a-z]+-?[a-z]*-?[a-z]*)":', content_str)

    # Filter to likely ASM fields (not URLs, not manifest)
    asm_hyphenated = []
    for key in hyphenated_keys:
        if "http" in key or "manifest" in key:
            continue
        # Known hyphenated keys that are OK
        if key in ["data-source-identifier", "data-source-feature"]:
            continue
        asm_hyphenated.append(key)

    if asm_hyphenated:
        unique = list(set(asm_hyphenated))[:10]
        result.add_warning(
            f"Found hyphenated field names (ASM uses spaces): {unique}"
            + (" ... and more" if len(set(asm_hyphenated)) > 10 else "")
        )
        result.add_info("Tip: Use 'sample identifier' not 'sample-identifier'")


def count_measurements(content_str: str) -> int:
    """Count measurement documents in ASM."""
    # Count occurrences of measurement document patterns
    count = len(re.findall(r'"measurement identifier":', content_str))
    if count == 0:
        count = len(re.findall(r'"measurement-identifier":', content_str))
    return count


def validate_measurements(content_str: str, result: ValidationResult):
    """Validate measurement documents."""
    count = count_measurements(content_str)
    result.metrics["measurement_count"] = count

    if count == 0:
        result.add_warning("No measurement documents found")
    else:
        result.add_info(f"Measurement count: {count}")


def validate_sample_roles(content_str: str, result: ValidationResult):
    """Check for valid sample roles."""
    roles = re.findall(r'"sample.role.type":\s*"([^"]+)"', content_str)
    if not roles:
        roles = re.findall(r'"sample role type":\s*"([^"]+)"', content_str)

    if roles:
        unknown_roles = [r for r in set(roles) if r not in VALID_SAMPLE_ROLES]
        if unknown_roles:
            result.add_warning(
                f"Unknown sample roles not in known list (as of {VALIDATION_RULES_DATE}): {unknown_roles}. "
                f"These may be valid Allotrope roles added after spec version {ASM_SPEC_VERSION}. "
                f"Verify at: {SCHEMA_SOURCE}"
            )


def validate_statistics(asm: Dict, content_str: str, result: ValidationResult):
    """Check for statistics documents where expected."""
    technique, _ = detect_technique(asm)

    has_stats = (
        "statistics aggregate document" in content_str.lower()
        or "statistics-aggregate-document" in content_str
    )

    result.metrics["has_statistics"] = has_stats

    # Statistics are required for multi-analyte profiling
    if "multi analyte" in technique or "multiplex" in content_str.lower():
        if not has_stats:
            result.add_warning(
                "No statistics aggregate document found - bead-based assays should include "
                "median, mean, CV, std dev per analyte"
            )
        else:
            result.add_info("Statistics document: Present")


def validate_units(content_str: str, result: ValidationResult):
    """Check for valid units."""
    # Find all unit values
    units = re.findall(r'"unit":\s*"([^"]+)"', content_str)

    # Check for common case-sensitivity issues
    case_issues = []
    for unit in set(units):
        if unit.lower() in ["rfu", "mfi"] and unit not in ["RFU", "MFI"]:
            case_issues.append(f"{unit} (should be uppercase)")
        elif unit in ["ul", "uL", "µl"] and unit != "μL":
            case_issues.append(f"{unit} (should be μL)")

    if case_issues:
        result.add_warning(f"Non-standard unit capitalization: {case_issues}")

    # Soft validation: check against known units list
    all_known_units = set()
    for unit_list in VALID_UNITS.values():
        all_known_units.update(unit_list)

    unknown_units = []
    for unit in set(units):
        # Skip units that have case issues (already reported above)
        if unit not in all_known_units and unit not in [u.lower() for u in case_issues]:
            unknown_units.append(unit)

    if unknown_units:
        result.add_warning(
            f"Unknown units not in known list (as of {VALIDATION_RULES_DATE}): {unknown_units}. "
            f"These may be valid Allotrope units added after spec version {ASM_SPEC_VERSION}. "
            f"Verify at: {SCHEMA_SOURCE}"
        )


def validate_metadata(content_str: str, result: ValidationResult):
    """Check for required metadata fields."""
    required_fields = [
        ("device system document", "equipment serial number"),
        ("data system document", "software name"),
        ("data system document", "software version"),
    ]

    missing = []
    for _, field in required_fields:
        if (
            field not in content_str.lower()
            and field.replace(" ", "-") not in content_str
        ):
            missing.append(field)

    if missing:
        result.add_warning(f"Missing recommended metadata: {missing}")


def validate_calculated_data(content_str: str, result: ValidationResult):
    """Check calculated data has proper traceability."""
    content_lower = content_str.lower()

    has_calculated = (
        "calculated data document" in content_lower
        or "calculated-data-document" in content_str
    )
    has_data_source = (
        "data source aggregate document" in content_lower
        or "data-source-aggregate-document" in content_str
    )

    result.metrics["has_calculated_data"] = has_calculated
    result.metrics["has_data_source_traceability"] = has_data_source

    if has_calculated:
        result.add_info("Calculated data document: Present")
        if not has_data_source:
            result.add_error(
                "Calculated data found without data-source-aggregate-document - "
                "traceability is required for audit/regulatory compliance"
            )
        else:
            result.add_info("Data source traceability: Present")

    # Check for calculated fields that might be incorrectly placed in measurement-document
    misplaced = []
    for field in SHOULD_BE_CALCULATED:
        # Check if field appears in measurement document context but not in calculated data
        field_pattern = field.replace("/", ".")
        if field_pattern in content_lower:
            # If we have the field but no calculated-data-document, it's misplaced
            if not has_calculated:
                misplaced.append(field)

    if misplaced:
        result.add_warning(
            f"Fields that should likely be in calculated-data-document: {misplaced[:5]}"
            + (f" ... and {len(misplaced)-5} more" if len(misplaced) > 5 else "")
        )


def validate_unique_identifiers(content_str: str, result: ValidationResult):
    """Validate that entities have unique identifiers for traceability."""
    # Count different identifier types
    measurement_ids = len(
        re.findall(r'"measurement identifier":\s*"[^"]+"', content_str)
    )
    if measurement_ids == 0:
        measurement_ids = len(
            re.findall(r'"measurement-identifier":\s*"[^"]+"', content_str)
        )

    calculated_ids = len(
        re.findall(r'"calculated data identifier":\s*"[^"]+"', content_str)
    )
    if calculated_ids == 0:
        calculated_ids = len(
            re.findall(r'"calculated-data-identifier":\s*"[^"]+"', content_str)
        )

    data_source_ids = len(
        re.findall(r'"data source identifier":\s*"[^"]+"', content_str)
    )
    if data_source_ids == 0:
        data_source_ids = len(
            re.findall(r'"data-source-identifier":\s*"[^"]+"', content_str)
        )

    result.metrics["measurement_identifiers"] = measurement_ids
    result.metrics["calculated_data_identifiers"] = calculated_ids
    result.metrics["data_source_identifiers"] = data_source_ids

    if measurement_ids == 0:
        result.add_warning(
            "No measurement identifiers found - required for traceability"
        )

    # If we have calculated data but no data source identifiers, that's a problem
    if calculated_ids > 0 and data_source_ids == 0:
        result.add_error(
            f"Found {calculated_ids} calculated data entries but no data source identifiers - "
            "each calculated value should reference its source"
        )


# =============================================================================
# NEW: NESTED DOCUMENT STRUCTURE VALIDATION
# =============================================================================


def validate_nested_document_structure(
    asm: Dict, content_str: str, result: ValidationResult
):
    """
    Validate that fields are properly nested in their correct documents.

    This checks for common mistakes like:
    - Sample fields flattened directly onto measurement instead of in 'sample document'
    - Device control fields flattened instead of in 'device control aggregate document'
    - Custom/vendor fields not wrapped in 'custom information document'
    """
    content_lower = content_str.lower()

    # Check if proper nested documents exist
    has_sample_doc = (
        '"sample document"' in content_lower or '"sample-document"' in content_str
    )
    has_device_control_doc = (
        '"device control aggregate document"' in content_lower
        or '"device-control-aggregate-document"' in content_str
    )
    has_custom_info_doc = (
        '"custom information document"' in content_lower
        or '"custom-information-document"' in content_str
    )

    result.metrics["has_sample_document"] = has_sample_doc
    result.metrics["has_device_control_document"] = has_device_control_doc
    result.metrics["has_custom_information_document"] = has_custom_info_doc

    # Parse ASM to check field locations
    def find_flattened_fields_in_measurements(obj, path=""):
        """Recursively find fields that appear directly on measurement documents."""
        issues = {"sample": [], "device_control": [], "custom": []}

        if isinstance(obj, dict):
            # Check if we're inside a measurement document
            in_measurement = (
                "measurement document" in path.lower() or "measurement-document" in path
            )
            in_sample_doc = (
                "sample document" in path.lower() or "sample-document" in path
            )
            in_device_control = (
                "device control" in path.lower() or "device-control" in path
            )
            in_custom_info = (
                "custom information" in path.lower() or "custom-information" in path
            )

            for key, value in obj.items():
                key_normalized = key.lower().replace("-", " ")
                new_path = f"{path}.{key}"

                # Check if this key should be nested but isn't
                if in_measurement and not in_sample_doc:
                    if key_normalized in [
                        f.lower().replace("-", " ") for f in SAMPLE_DOCUMENT_FIELDS
                    ]:
                        issues["sample"].append(key)

                if in_measurement and not in_device_control:
                    if key_normalized in [
                        f.lower().replace("-", " ") for f in DEVICE_CONTROL_FIELDS
                    ]:
                        issues["device_control"].append(key)

                if in_measurement and not in_custom_info:
                    if key_normalized in [
                        f.lower().replace("-", " ") for f in CUSTOM_INFO_FIELDS
                    ]:
                        issues["custom"].append(key)

                # Recurse
                child_issues = find_flattened_fields_in_measurements(value, new_path)
                for k in issues:
                    issues[k].extend(child_issues[k])

        elif isinstance(obj, list):
            for i, item in enumerate(obj):
                child_issues = find_flattened_fields_in_measurements(
                    item, f"{path}[{i}]"
                )
                for k in issues:
                    issues[k].extend(child_issues[k])

        return issues

    issues = find_flattened_fields_in_measurements(asm)
    flattened_sample_fields = list(set(issues["sample"]))
    flattened_device_control_fields = list(set(issues["device_control"]))
    flattened_custom_fields = list(set(issues["custom"]))

    # Report issues
    if flattened_sample_fields:
        result.add_error(
            f"Fields that should be nested in 'sample document' are flattened on measurement: "
            f"{flattened_sample_fields[:5]}"
            + (
                f" ... and {len(flattened_sample_fields)-5} more"
                if len(flattened_sample_fields) > 5
                else ""
            )
        )
        result.add_info(
            "Tip: Wrap sample fields in a 'sample document' object inside each measurement"
        )

    if flattened_device_control_fields:
        result.add_error(
            f"Fields that should be nested in 'device control aggregate document' are flattened: "
            f"{flattened_device_control_fields[:5]}"
            + (
                f" ... and {len(flattened_device_control_fields)-5} more"
                if len(flattened_device_control_fields) > 5
                else ""
            )
        )
        result.add_info(
            "Tip: Wrap device control fields in 'device control aggregate document' → 'device control document'"
        )

    if flattened_custom_fields:
        result.add_warning(
            f"Vendor-specific fields that should be in 'custom information document': "
            f"{flattened_custom_fields[:5]}"
            + (
                f" ... and {len(flattened_custom_fields)-5} more"
                if len(flattened_custom_fields) > 5
                else ""
            )
        )


def validate_liquid_handler_structure(
    asm: Dict, content_str: str, result: ValidationResult
):
    """
    Specific validation for liquid handler ASM documents.

    Checks for:
    - Proper transfer pairing (aspirate + dispense = 1 measurement)
    - Source/destination field pairs
    - Aspiration volume + transfer volume instead of single volume
    """
    technique, _ = detect_technique(asm)

    # Only run for liquid handler techniques
    if "liquid" not in technique.lower() and "handler" not in technique.lower():
        # Also check content for liquid handler indicators
        content_lower = content_str.lower()
        if not any(
            kw in content_lower
            for kw in ["aspirate", "dispense", "liquid handler", "biomek"]
        ):
            return

    result.add_info("Liquid handler specific validation...")

    content_lower = content_str.lower()

    # Check for proper volume field structure
    has_aspiration_volume = (
        "aspiration volume" in content_lower or "aspiration-volume" in content_str
    )
    has_transfer_volume = (
        "transfer volume" in content_lower or "transfer-volume" in content_str
    )
    has_single_volume = (
        '"volume"' in content_str
        and not has_aspiration_volume
        and not has_transfer_volume
    )

    if has_single_volume and not has_aspiration_volume:
        result.add_warning(
            "Liquid handler ASM uses single 'volume' field - "
            "consider using 'aspiration volume' and 'transfer volume' for full transfer semantics"
        )

    if has_aspiration_volume and has_transfer_volume:
        result.add_info("Volume fields: Proper aspiration/transfer volume structure")

    # Check for source/destination pairing
    has_source_dest = (
        "source location" in content_lower or "source-location" in content_str
    ) and (
        "destination location" in content_lower or "destination-location" in content_str
    )

    has_separate_transfer_type = (
        "transfer type" in content_lower or "transfer-type" in content_str
    )

    if has_separate_transfer_type and not has_source_dest:
        result.add_warning(
            "Found 'transfer type' field (Aspirate/Dispense as separate records) - "
            "proper ASM pairs source→destination in single measurement with 'source location identifier' "
            "and 'destination location identifier'"
        )
        result.add_info(
            "Tip: Pair aspirate+dispense operations by probe number into single transfer measurements"
        )

    if has_source_dest:
        result.add_info("Source/destination: Proper paired transfer structure")

    # Check for labware name fields in custom information document
    has_labware_names = (
        "source labware name" in content_lower
        or "destination labware name" in content_lower
    )

    if has_labware_names:
        result.add_info(
            "Labware names: Present (should be in custom information document)"
        )


def compare_to_reference(
    asm: Dict,
    reference: Dict,
    content_str: str,
    ref_content: str,
    result: ValidationResult,
):
    """Compare generated ASM to reference ASM."""
    result.add_info("Comparing to reference ASM...")

    # Compare techniques
    gen_tech, _ = detect_technique(asm)
    ref_tech, _ = detect_technique(reference)

    if gen_tech.replace("-", " ") != ref_tech.replace("-", " "):
        result.add_error(
            f"Technique mismatch: generated '{gen_tech}' vs reference '{ref_tech}'"
        )

    # Compare measurement counts
    gen_count = count_measurements(content_str)
    ref_count = count_measurements(ref_content)

    result.metrics["reference_measurement_count"] = ref_count

    if gen_count != ref_count:
        diff = ref_count - gen_count
        if diff > 0:
            result.add_error(
                f"Missing {diff} measurements: generated {gen_count} vs reference {ref_count}"
            )
        else:
            result.add_warning(
                f"Extra {-diff} measurements: generated {gen_count} vs reference {ref_count}"
            )

    # Compare sample roles
    gen_roles = set(re.findall(r'"sample.role.type":\s*"([^"]+)"', content_str))
    ref_roles = set(re.findall(r'"sample role type":\s*"([^"]+)"', ref_content))

    missing_roles = ref_roles - gen_roles
    if missing_roles:
        result.add_warning(f"Missing sample roles from reference: {missing_roles}")

    # Compare nested document presence
    ref_has_sample_doc = '"sample document"' in ref_content.lower()
    gen_has_sample_doc = (
        '"sample document"' in content_str.lower() or '"sample-document"' in content_str
    )

    if ref_has_sample_doc and not gen_has_sample_doc:
        result.add_error(
            "Reference has 'sample document' but generated ASM does not - fields may be incorrectly flattened"
        )

    ref_has_device_control = (
        '"device control aggregate document"' in ref_content.lower()
    )
    gen_has_device_control = (
        '"device control aggregate document"' in content_str.lower()
        or '"device-control-aggregate-document"' in content_str
    )

    if ref_has_device_control and not gen_has_device_control:
        result.add_error(
            "Reference has 'device control aggregate document' but generated ASM does not"
        )

    ref_has_custom_info = '"custom information document"' in ref_content.lower()
    gen_has_custom_info = (
        '"custom information document"' in content_str.lower()
        or '"custom-information-document"' in content_str
    )

    if ref_has_custom_info and not gen_has_custom_info:
        result.add_warning(
            "Reference has 'custom information document' for vendor fields but generated ASM does not"
        )


def validate_asm(
    filepath: str, reference_path: Optional[str] = None, strict: bool = False
) -> ValidationResult:
    """
    Validate ASM JSON file.

    Args:
        filepath: Path to ASM JSON file
        reference_path: Optional path to reference ASM for comparison
        strict: If True, treat warnings as errors

    Returns:
        ValidationResult with errors, warnings, and metrics
    """
    result = ValidationResult()

    # Load ASM file
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content_str = f.read()
            asm = json.loads(content_str)
    except json.JSONDecodeError as e:
        result.add_error(f"Invalid JSON: {e}")
        return result
    except FileNotFoundError:
        result.add_error(f"File not found: {filepath}")
        return result

    result.add_info(f"Validating: {filepath}")

    # Run validations
    validate_manifest(asm, result)
    validate_technique(asm, result, content_str)
    validate_naming_conventions(content_str, result)
    validate_measurements(content_str, result)
    validate_sample_roles(content_str, result)
    validate_statistics(asm, content_str, result)
    validate_units(content_str, result)
    validate_metadata(content_str, result)
    validate_calculated_data(content_str, result)
    validate_unique_identifiers(content_str, result)

    # NEW: Nested document structure validation
    validate_nested_document_structure(asm, content_str, result)
    validate_liquid_handler_structure(asm, content_str, result)

    # Compare to reference if provided
    if reference_path:
        try:
            with open(reference_path, "r", encoding="utf-8") as f:
                ref_content = f.read()
                reference = json.loads(ref_content)
            compare_to_reference(asm, reference, content_str, ref_content, result)
        except Exception as e:
            result.add_warning(f"Could not load reference file: {e}")

    # In strict mode, convert warnings to errors
    if strict:
        result.errors.extend([w.replace("WARNING", "ERROR") for w in result.warnings])
        result.warnings = []

    return result


def main():
    parser = argparse.ArgumentParser(description="Validate ASM JSON output")
    parser.add_argument("input", help="ASM JSON file to validate")
    parser.add_argument("--reference", "-r", help="Reference ASM file for comparison")
    parser.add_argument(
        "--strict", "-s", action="store_true", help="Treat warnings as errors"
    )
    parser.add_argument("--quiet", "-q", action="store_true", help="Only show errors")

    args = parser.parse_args()

    result = validate_asm(args.input, args.reference, args.strict)

    if args.quiet:
        if result.errors:
            for error in result.errors:
                print(error)
            sys.exit(1)
        sys.exit(0)

    result.print_report()
    sys.exit(0 if result.is_valid() else 1)


if __name__ == "__main__":
    main()
````
