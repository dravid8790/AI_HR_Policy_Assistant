
const form = document.getElementById("chat-form");
const input = document.getElementById("question");
const messages = document.getElementById("messages");
const send = document.getElementById("send");
const feedback = document.getElementById("feedback");
let lastAnswer = null;

function addMessage(text, who, category) {
  const wrap = document.createElement("div");
  wrap.className = `message ${who}`;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  // Render plain text safely; preserve line breaks.
  bubble.textContent = text.replace(/\*\*(.*?)\*\*/g, "$1").replace(/\*(.*?)\*/g, "$1");
  wrap.appendChild(bubble);
  const meta = document.createElement("small");
  meta.textContent = who === "user" ? "You · now" : `Assistant · ${category || "response"}`;
  wrap.appendChild(meta);
  messages.appendChild(wrap);
  messages.scrollTop = messages.scrollHeight;
}
async function ask(question) {
  addMessage(question, "user");
  send.disabled = true; send.textContent = "Thinking…";
  feedback.hidden = true;
  try {
    const res = await fetch("/api/chat", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({message:question})});
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Unable to get a response.");
    addMessage(data.reply, "bot", data.category);
    lastAnswer = data;
    feedback.hidden = false;
    document.getElementById("feedback-status").textContent = "";
  } catch (err) { addMessage(err.message, "bot", "error"); }
  finally { send.disabled = false; send.textContent = "Send ↗"; input.focus(); }
}
form.addEventListener("submit", e => { e.preventDefault(); const q=input.value.trim(); if(q){input.value=""; ask(q);} });
document.querySelectorAll("[data-question]").forEach(btn => btn.addEventListener("click", () => ask(btn.dataset.question)));
feedback.querySelectorAll("[data-rating]").forEach(btn => btn.addEventListener("click", async () => {
  const status = document.getElementById("feedback-status");
  try { const res=await fetch("/api/feedback",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({rating:btn.dataset.rating})}); const data=await res.json(); status.textContent=data.message || data.error; }
  catch { status.textContent="Feedback could not be saved."; }
}));
