import { useEffect, useRef, useState } from "react";
import { createRoot } from "react-dom/client";
import Markdown from "react-markdown";
import gfm from "remark-gfm";
import {
  Send,
  Plus,
  PanelLeft,
  Sun,
  Moon,
  ArrowUp,
  ArrowUpRight,
  BookOpen,
  Calculator,
  Compass,
  Copy,
  Check,
  Trash2,
  MessagesSquare,
  MessageSquare,
  Search,
  LoaderCircle,
  FileText,
  FolderOpen,
} from "lucide-react";
import "@fontsource-variable/manrope";
import "./style.css";
import Flight from "./Flight";
import { ask, health, historyFor, removeChat } from "./api";

const ideas = [
  [Compass, "Find a course", "Where can I start with no coding experience?"],
  [BookOpen, "Explore skills", "Which course teaches SQL and data analysis?"],
  [
    Calculator,
    "Check my budget",
    "Can I afford DA201 with a budget of ₹10,000?",
  ],
];
function Reply({ text }) {
  const [label, setLabel] = useState("Copy");
  async function copy() {
    try {
      await navigator.clipboard.writeText(text);
      setLabel("Copied");
    } catch {
      setLabel("Select text to copy");
    }
    setTimeout(() => setLabel("Copy"), 1800);
  }
  return (
    <section className="answer">
      <strong className="flex items-center gap-2">
        <Send size={17} color="var(--accent)" />
        EduPilot
      </strong>
      <div className="markdown">
        <Markdown remarkPlugins={[gfm]} disallowedElements={["img"]}>
          {text}
        </Markdown>
      </div>
      <button className="muted flex items-center gap-1 text-xs" onClick={copy}>
        {label === "Copied" ? <Check size={14} /> : <Copy size={14} />}
        {label}
      </button>
    </section>
  );
}
function loadChats() {
  try {
    return JSON.parse(localStorage.getItem("edu.chats") || "[]");
  } catch {
    return [];
  }
}
function App() {
  const [chats, setChats] = useState(loadChats);
  const [id, setId] = useState("");
  const [items, setItems] = useState([]);
  const [draft, setDraft] = useState("");
  const [pending, setPending] = useState("");
  const [filter, setFilter] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const [online, setOnline] = useState(null);
  const [dark, setDark] = useState(
    () => localStorage.getItem("edu.theme") === "dark",
  );
  const [open, setOpen] = useState(() => innerWidth > 760);
  const input = useRef(),
    bottom = useRef();
  const welcome = !items.length && !pending;
  useEffect(() => {
    function ping() {
      health()
        .then(() => setOnline(true))
        .catch(() => setOnline(false));
    }
    ping();
    const timer = setInterval(ping, 30000);
    return () => clearInterval(timer);
  }, []);
  useEffect(() => {
    localStorage.setItem("edu.theme", dark ? "dark" : "light");
  }, [dark]);
  useEffect(() => {
    localStorage.setItem("edu.chats", JSON.stringify(chats));
  }, [chats]);
  useEffect(() => {
    bottom.current?.scrollIntoView({ block: "end" });
  }, [pending, items]);
  function closeMobile() {
    if (innerWidth <= 760) setOpen(false);
  }
  function reset() {
    setId("");
    setItems([]);
    setDraft("");
    setError("");
    setFilter("");
    closeMobile();
    input.current?.focus();
  }
  async function restore(key) {
    if (busy) return;
    setBusy(true);
    setError("");
    closeMobile();
    try {
      const { turns } = await historyFor(key);
      setId(key);
      setItems(turns);
      setDraft("");
      if (!chats.some((c) => c.id === key))
        setChats([{ id: key, title: turns[0]?.user || key }, ...chats]);
    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  }
  function byName() {
    const name = window
      .prompt("Open a local session by ID, for example courses")
      ?.trim();
    if (!name) return;
    if (!/^[a-zA-Z0-9_-]{1,40}$/.test(name)) {
      closeMobile();
      setError("Use 1–40 letters, numbers, hyphens or underscores.");
      return;
    }
    restore(name);
  }
  async function clear() {
    if (
      !confirm(
        "Delete ALL saved turns for this session, including older messages? This cannot be undone.",
      )
    )
      return;
    setBusy(true);
    try {
      await removeChat(id);
      setChats(chats.filter((c) => c.id !== id));
      reset();
    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  }
  async function send() {
    const q = draft.trim();
    if (!q || busy) return;
    const key = id || crypto.randomUUID();
    const entry = chats.find((c) => c.id === key) || {
      id: key,
      title: q.slice(0, 70),
    };
    setId(key);
    setChats([entry, ...chats.filter((c) => c.id !== key)]);
    setFilter("");
    setDraft("");
    setBusy(true);
    setPending(q);
    setError("");
    try {
      const { reply } = await ask(key, q);
      setItems([...items, { user: q, assistant: reply }]);
      setOnline(true);
    } catch (e) {
      setError(e.message + " Check history before resending.");
      setDraft(q);
    } finally {
      setPending("");
      setBusy(false);
    }
  }
  const visible = chats.filter((c) =>
    c.title.toLowerCase().includes(filter.toLowerCase()),
  );
  return (
    <div className={"app flex " + (dark ? "dark " : "") + (open ? "open" : "")}>
      {open && (
        <button
          aria-label="Dismiss sidebar"
          className="veil"
          onClick={() => setOpen(false)}
        />
      )}
      <aside>
        <div className="flex items-center justify-between">
          <strong className="brand flex items-center gap-2">
            <i>
              <Send size={19} />
            </i>
            EduPilot <span>AI</span>
          </strong>
          <button
            className="icon"
            aria-label="Close sidebar"
            onClick={() => setOpen(false)}
          >
            <PanelLeft size={18} />
          </button>
        </div>
        <button className="new" disabled={busy} onClick={reset}>
          <Plus size={18} />
          New chat
        </button>
        <label className="search">
          <Search size={17} />
          <input
            aria-label="Search chats"
            placeholder="Search chats"
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
          />
        </label>
        <h3>RECENT CHATS</h3>
        <nav className="flex-1 overflow-y-auto">
          {!visible.length && (
            <div className="empty">
              <MessagesSquare size={23} />
              {chats.length ? "No matches" : "Your chats will appear here"}
            </div>
          )}
          {visible.map((c) => (
            <button
              key={c.id}
              title={c.title}
              disabled={busy}
              onClick={() => restore(c.id)}
              className={id === c.id ? "active" : ""}
            >
              <MessageSquare size={15} />
              <span className="truncate">{c.title}</span>
            </button>
          ))}
        </nav>
        <button className="byname" onClick={byName} disabled={busy}>
          <FolderOpen size={17} />
          Open by session ID
        </button>
        <div className="profile">
          <b>VP</b>
          <div>
            Vipin<small>Local workspace</small>
          </div>
        </div>
      </aside>
      <main className="min-w-0 flex-1 flex flex-col">
        <header className="flex items-center gap-3">
          {!open && (
            <button
              aria-label="Open sidebar"
              className="icon"
              onClick={() => setOpen(true)}
            >
              <PanelLeft size={19} />
            </button>
          )}
          <strong className="truncate">
            {id
              ? chats.find((c) => c.id === id)?.title || id
              : "Course assistant"}
          </strong>
          <div className="flex-1" />
          {id && (
            <button
              aria-label="Delete session"
              className="icon"
              onClick={clear}
              disabled={busy}
            >
              <Trash2 size={17} />
            </button>
          )}
          <span className={"status " + (online ? "up" : "")}>
            <i />
            {online === null
              ? "Checking"
              : online
                ? "API online"
                : "API offline"}
          </span>
          <button
            className="icon"
            aria-label="Switch theme"
            onClick={() => setDark(!dark)}
          >
            {dark ? <Sun size={19} /> : <Moon size={19} />}
          </button>
        </header>
        <div className={"scroll " + (welcome ? "welcome" : "")}>
          {welcome ? (
            <div className="intro">
              <Flight />
              <h1>
                What would you like to <em>learn?</em>
              </h1>
              <p className="muted">
                Explore courses, check fees and plan your next step.
              </p>
              <div className="ideas">
                {ideas.map(([Icon, title, q]) => (
                  <button
                    disabled={busy}
                    key={title}
                    onClick={() => {
                      setDraft(q);
                      input.current.focus();
                    }}
                  >
                    <div className="flex justify-between items-center">
                      <i>
                        <Icon size={19} />
                      </i>
                      <ArrowUpRight size={17} className="muted" />
                    </div>
                    <strong>{title}</strong>
                    <span>{q}</span>
                  </button>
                ))}
              </div>
            </div>
          ) : (
            <div className="thread">
              {items.map((item, i) => (
                <article key={id + i}>
                  <div className="mine">{item.user}</div>
                  <Reply text={item.assistant} />
                </article>
              ))}
              {pending && <div className="mine">{pending}</div>}
              {busy && (
                <div role="status" className="muted flex items-center gap-2">
                  <LoaderCircle size={17} className="animate-spin" />
                  Working…
                </div>
              )}
              <div ref={bottom} />
            </div>
          )}
        </div>
        <footer>
          {error && <p role="alert">{error}</p>}
          <form
            onSubmit={(e) => {
              e.preventDefault();
              send();
            }}
          >
            <textarea
              ref={input}
              rows="2"
              maxLength={2000}
              aria-label="Question"
              placeholder="Ask about a course, skill or budget…"
              value={draft}
              disabled={busy}
              onChange={(e) => setDraft(e.target.value)}
              onKeyDown={(e) => {
                if (
                  e.key === "Enter" &&
                  !e.shiftKey &&
                  !e.nativeEvent.isComposing
                ) {
                  e.preventDefault();
                  send();
                }
              }}
            />
            <div className="flex items-center justify-between">
              <span className="file">
                <FileText size={14} />
                EduPilot_Courses.pdf
              </span>
              <button
                aria-label="Send message"
                disabled={busy || !draft.trim()}
                className="submit"
              >
                {busy ? <LoaderCircle className="animate-spin" /> : <ArrowUp />}
              </button>
            </div>
          </form>
          <small>
            {id
              ? "Reopened chats show the latest 4 exchanges."
              : "Sample catalogue · Use fictional data only."}{" "}
            Verify important details.
          </small>
        </footer>
      </main>
    </div>
  );
}
createRoot(document.getElementById("root")).render(<App />);
