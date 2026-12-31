async function request(path, options) {
  let response;
  try {
    response = await fetch("/api" + path, options);
  } catch {
    throw new Error("Cannot reach the server. Check both terminals.");
  }
  const data = await response.json().catch(() => null);
  if (!response.ok || !data) {
    throw new Error(
      typeof data?.detail === "string"
        ? data.detail
        : "Server unavailable. Check that FastAPI is running on port 8000.",
    );
  }
  return data;
}

export const health = () => request("/health");
export const historyFor = (id) => request("/history/" + encodeURIComponent(id));
export const removeChat = (id) =>
  request("/history/" + encodeURIComponent(id) + "?confirm=true", {
    method: "DELETE",
  });
export const ask = (session_id, message) =>
  request("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id, message }),
  });
