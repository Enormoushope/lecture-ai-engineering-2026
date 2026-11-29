# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎・実装（両方）
- やったこと：
  - 基礎：既存の `tools.get_lecture_summary` を `app/mcp_server.py` に登録し、MCP ツールとして公開しました。
  - 実装：既存の `make_quiz` がなかったため、`app/tools.py` に用語集から3問を作る関数を追加し、`app/mcp_server.py` に登録しました。用語集にない回には、利用可能な回を示すメッセージを返すようにしました。
- 結果：
  - 基礎：一覧に `glossary_get_lecture_summary` が追加されました。「第2回では何を学びますか？」では `glossary_get_lecture_summary({'lecture': 2})` が呼ばれ、回答は「ファインチューニングとLoRA」がテーマと説明しました。要点として、事前学習とファインチューニングの違い、SFT、PEFT/LoRA、QLoRA、過学習を挙げ、ColabでのLoRA学習演習も案内しました。
  - 実装（作成成功）：第1回の依頼では `glossary_make_quiz({'lecture': 1})` が呼ばれ、3問が出ました。内容は「AIエンジニアリング」「評価と改善のサイクル」「LLM」の定義を読んで用語を答える問題でした。第4回では `glossary_make_quiz({'lecture': 4})` が呼ばれ、「評価セット」「エッジケース」「ルーブリック」に関する3問が出ました。
  - 実装（対象外）：第5回では戻り値が `第5回のクイズは作れません。用語集がある回: 1, 2, 3, 4, 6` となり、モデルは第1・2・3・4・6回を案内しました。第99回でも同じ形式のメッセージが返り、モデルは用語集に回がないため作成できないと説明しました。
  - 自動テスト：[test_tools.py](../../tests/test_tools.py) で有効な5回（1・2・3・4・6回）の各3問と、用語集のない入力（-1・0・5・7・99回）の案内を確認しました。`uv run pytest -q` は31件すべて成功しました。
- 気づき・疑問：基礎は既存関数の公開、実装は新しい関数の作成と複数の入力での検証でした。クイズの対象回は講義要約ファイルではなく、用語集に登録された回で判定しています。
