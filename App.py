
import streamlit as st

# पेजचे नाव आणि आयकॉन
st.set_page_config(page_title="Nili AI Assistant", page_icon="🤖")

st.title("🤖 Nili - तुमची मराठी AI असिस्टंट")
st.caption("लवकरच Gemini आणि ChatGPT सोबत...")

# चॅटचा इतिहास लक्षात ठेवण्यासाठी
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "नमस्कार! मी Nili आहे. मी तुम्हाला कशी मदत करू शकते?"}
    ]

# आधीचे मेसेजेस दाखवा
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# युझरने मेसेज पाठवला की काय करायचे
if prompt := st.chat_input("तुमचा प्रश्न इथे मराठीत लिहा..."):
    # युझरचा मेसेज स्क्रीनवर दाखवा
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Nili चे तात्पुरते उत्तर (नंतर आपण इथे API Key जोडू)
    reply = f"तुम्ही विचारलं: '{prompt}'. सध्या माझे ॲप तयार होत आहे. API Key जोडली की मी तुम्हाला अचूक उत्तर देईन!"
    
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
