import streamlit as st
import random


def main():
    """Display a random quote when the user clicks the button."""
    st.title("ランダム名言ボット")
    st.write("ボタンを押して名言をランダムに表示してみましょう。")

    # List of quotes (you can add more or update these as you like)
    quotes = [
        "継続は力なり。",  # Persistence is power.
        "失敗は成功のもと。",  # Failure is the source of success.
        "思い立ったが吉日。",  # There's no time like the present.
        "七転び八起き。",  # Fall down seven times, get up eight.
        "知は力なり。",  # Knowledge is power.
        "凡事徹底。",  # Excellence in every ordinary task.
        "一期一会。",  # Every encounter is once in a lifetime.
    ]

    # When the button is clicked, display a random quote
    if st.button("名言を生成"):
        quote = random.choice(quotes)
        st.success(quote)


if __name__ == "__main__":
    main()