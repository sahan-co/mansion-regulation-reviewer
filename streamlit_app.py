import streamlit as st
import anthropic
import PyPDF2
import io
import base64
from typing import Optional

# ページ設定
st.set_page_config(
    page_title="マンション管理規約レビューサービス",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS スタイリング
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        color: #2c3e50;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.5rem;
        margin: 1.5rem 0 1rem 0;
    }
    .info-box {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #17a2b8;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def init_anthropic_client():
    """Claude APIクライアントを初期化"""
    try:
        api_key = st.secrets["ANTHROPIC_API_KEY"]
        return anthropic.Anthropic(api_key=api_key)
    except KeyError:
        st.error("⚠️ Claude APIキーが設定されていません。Streamlit Secretsで ANTHROPIC_API_KEY を設定してください。")
        st.info("📖 設定方法: アプリ管理画面 → Secrets → ANTHROPIC_API_KEY = \"your-key\"")
        st.stop()
    except Exception as e:
        st.error(f"⚠️ Claude APIクライアントの初期化に失敗しました: {str(e)}")
        st.stop()

def extract_text_from_pdf(pdf_file) -> str:
    """PDFファイルからテキストを抽出"""
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        st.error(f"PDFの読み込みに失敗しました: {str(e)}")
        return ""

def create_review_prompt(regulation_text: str, mansion_info: dict) -> str:
    """レビュー用のプロンプトを作成"""
    prompt = f"""
あなたは日本のマンション管理法と区分所有法に精通した専門家です。
国土交通省の「マンション標準管理規約」を基準として、提供されたマンション管理規約をレビューし、改訂案を提案してください。

## マンション基本情報
- 種類: {mansion_info['type']}
- 戸数: {mansion_info['units']}戸
- 築年数: {mansion_info['age']}年
- ペット飼育: {mansion_info['pets']}
- 民泊・賃貸: {mansion_info['rental']}

## レビュー対象の管理規約
{regulation_text}

## 指示
1. 既存規約を標準管理規約と比較分析
2. 法的整合性をチェック
3. マンション特性に応じた改訂提案
4. 優先度の高い改訂項目を明示
5. 具体的な条文案を提示

以下の形式で回答してください：

### 📋 総合評価
- 法的整合性: [5段階評価]
- 標準管理規約との整合度: [%]
- 総合コメント: [簡潔な評価]

### 🔍 主要な改訂提案（優先度順）
1. **[条項名]**
   - 現行: [現在の条文]
   - 問題点: [具体的な問題]
   - 改訂案: [新しい条文案]
   - 理由: [改訂の根拠]

### ⚠️ 注意事項
- 法的リスクがある項目
- 総会承認が必要な変更
- 追加で作成すべき規則

回答は日本語で、分かりやすく構造化してください。
"""
    return prompt

def main():
    # ヘッダー
    st.markdown('<h1 class="main-header">🏢 マンション管理規約レビューサービス</h1>', unsafe_allow_html=True)
    
    # 説明
    st.markdown("""
    <div class="info-box">
    <strong>📖 このサービスについて</strong><br>
    国土交通省の「マンション標準管理規約」に基づき、既存のマンション管理規約をClaude 3.5 Haikuがレビューし、
    改訂案を提案します。法的整合性の確認やマンション特性に応じたカスタマイズ提案を行います。<br>
    <small>💡 Claude 3.5 Haikuを使用することで、高速かつ低コストでレビューを提供します。</small>
    </div>
    """, unsafe_allow_html=True)
    
    # Claude APIクライアント初期化
    client = init_anthropic_client()
    
    # サイドバー：マンション情報入力
    with st.sidebar:
        st.markdown('<h2 class="section-header">📝 マンション基本情報</h2>', unsafe_allow_html=True)
        
        mansion_type = st.selectbox(
            "マンションの種類",
            ["単棟型", "団地型", "複合用途型"],
            help="建物の構成に応じて選択してください"
        )
        
        units = st.number_input(
            "戸数",
            min_value=1,
            max_value=1000,
            value=50,
            help="マンションの総戸数を入力してください"
        )
        
        age = st.number_input(
            "築年数",
            min_value=0,
            max_value=100,
            value=10,
            help="建築からの経過年数を入力してください"
        )
        
        pets = st.selectbox(
            "ペット飼育",
            ["禁止", "条件付き許可", "許可"],
            help="現在または希望するペット飼育方針"
        )
        
        rental = st.selectbox(
            "民泊・賃貸",
            ["禁止", "制限付き許可", "許可"],
            help="民泊や賃貸に関する方針"
        )
    
    # メインエリア
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<h2 class="section-header">📄 管理規約アップロード</h2>', unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader(
            "管理規約ファイルを選択してください",
            type=['pdf', 'txt'],
            help="PDF形式またはテキスト形式のファイルをアップロードしてください"
        )
        
        regulation_text = ""
        
        if uploaded_file is not None:
            if uploaded_file.type == "application/pdf":
                with st.spinner("PDFを読み込み中..."):
                    regulation_text = extract_text_from_pdf(uploaded_file)
            else:
                regulation_text = str(uploaded_file.read(), "utf-8")
            
            if regulation_text:
                st.success(f"✅ ファイルを読み込みました（{len(regulation_text)}文字）")
                
                # テキストプレビュー
                with st.expander("📖 読み込み内容プレビュー"):
                    st.text_area(
                        "内容確認",
                        regulation_text[:1000] + "..." if len(regulation_text) > 1000 else regulation_text,
                        height=200,
                        disabled=True
                    )
    
    with col2:
        st.markdown('<h2 class="section-header">🤖 AIレビュー実行</h2>', unsafe_allow_html=True)
        
        if st.button("📊 レビューを開始", type="primary", use_container_width=True):
            if not regulation_text:
                st.error("⚠️ 管理規約ファイルをアップロードしてください")
                return
            
            mansion_info = {
                'type': mansion_type,
                'units': units,
                'age': age,
                'pets': pets,
                'rental': rental
            }
            
            with st.spinner("🔍 Claude 3.5 Haikuが管理規約をレビュー中...（30秒〜1分程度）"):
                try:
                    prompt = create_review_prompt(regulation_text, mansion_info)
                    
                    # Claude 3 Haiku を使用（高速・低コスト・確実に動作）
                    message = client.messages.create(
                        model="claude-3-haiku-20240307",
                        max_tokens=4000,
                        temperature=0.1,
                        messages=[
                            {"role": "user", "content": prompt}
                        ]
                    )
                    
                    review_result = message.content[0].text
                    
                    # 結果表示
                    st.markdown('<h2 class="section-header">📋 レビュー結果</h2>', unsafe_allow_html=True)
                    st.markdown(review_result)
                    
                    # ダウンロードボタン
                    st.download_button(
                        label="📥 レビュー結果をダウンロード",
                        data=review_result,
                        file_name=f"管理規約レビュー結果_{mansion_type}_{units}戸.md",
                        mime="text/markdown"
                    )
                    
                except Exception as e:
                    st.error(f"⚠️ レビュー処理中にエラーが発生しました: {str(e)}")
    
    # フッター
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.9rem;">
    ⚠️ <strong>重要</strong>: このレビュー結果は参考情報です。最終的な規約改訂には管理組合総会での承認と、
    必要に応じて専門家による法的レビューが必要です。
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()