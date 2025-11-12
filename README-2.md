# 🎭 Role-based Chatbot — Streamlit + OpenAI

A Streamlit-based role-playing chatbot designed for arts and creative study environments.

## 简要说明（中文）
这是一个基于 Streamlit 与 OpenAI 的角色型聊天机器人示例程序，适合部署到 Streamlit Cloud，或在 Google Colab 通过 ngrok 暴露进行测试。

## 간단 설명 (한국어)
이 프로젝트는 Streamlit과 OpenAI를 활용한 역할 기반 챗봇 예제입니다. Streamlit Cloud에 배포하거나 Colab에서 ngrok으로 테스트할 수 있습니다.

---

## Quick Start (Local)

1. 安装依赖 / 의존성 설치:
    pip install -r requirements.txt

2. 设置 OpenAI API Key:
    export OPENAI_API_KEY="your_api_key_here"

3. 运行应用 / 앱 실행:
    streamlit run app.py

---

## Deploy on Streamlit Cloud

1. 创建 GitHub 仓库并将本项目文件推上去。
2. 打开 https://share.streamlit.io ，连接你的 GitHub 仓库。
3. 在 Streamlit Cloud 的 Settings → Secrets 添加 `OPENAI_API_KEY`。

배포 요약 (한국어): GitHub에 푸시 후 Streamlit Cloud에서 저장소 연결, Secrets에 OPENAI_API_KEY 설정하면 됩니다.

---

## Test in Google Colab

1. 打开 colab_deploy.ipynb，运行每个 cell。
2. Notebook 会安装依赖、克隆仓库（或 pull 更新）、并通过 ngrok 暴露本地 Streamlit 服务。
