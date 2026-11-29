"use client";
import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { act, ErrorBox, useApi } from "@/components/admin";
import { api, getToken, PUBLIC_API } from "@/lib/api";
import { dt, eur } from "@/lib/format";
import "../../links.css";

type Pub = {
  id: number; caption: string; media_url: string | null; price_cents: number; deal_title: string | null;
  scheduled_at: string | null; status: string; dry_run: boolean;
};
type Digest = { text: string; count: number; generated_at: string };

const QUEUE = "/api/publications?platform=whatsapp&status=wartet_auf_freigabe";

/** Bild als Blob laden: erst direkt (Medien-URL, CORS), sonst über den API-Proxy mit Login. */
async function loadImage(p: Pub): Promise<File | null> {
  const name = `dealfehler-${p.id}.png`;
  const attempts: [string, RequestInit][] = [];
  if (p.media_url) attempts.push([p.media_url, { mode: "cors", credentials: "omit" }]);
  const token = getToken();
  attempts.push([`${PUBLIC_API}/api/whatsapp/publications/${p.id}/image`,
    { mode: "cors", headers: token ? { Authorization: `Bearer ${token}` } : {} }]);
  for (const [url, init] of attempts) {
    try {
      const res = await fetch(url, init);
      if (!res.ok) continue;
      const blob = await res.blob();
      if (!blob.type.startsWith("image/")) continue;
      return new File([blob], name, { type: blob.type });
    } catch {
      /* nächster Versuch */
    }
  }
  return null;
}

async function copy(text: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    return false;
  }
}

function download(file: File) {
  const url = URL.createObjectURL(file);
  const a = document.createElement("a");
  a.href = url;
  a.download = file.name;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 5000);
}

function canShareFiles(file: File | null | undefined): boolean {
  if (!file || typeof navigator === "undefined" || !navigator.share || !navigator.canShare) return false;
  try {
    return navigator.canShare({ files: [file] });
  } catch {
    return false;
  }
}

function QueueItem({ p, file, onDone }: { p: Pub; file: File | null | undefined; onDone: () => void }) {
  const [note, setNote] = useState<string | null>(null);
  const [shared, setShared] = useState(false);
  const shareable = canShareFiles(file);

  const share = async () => {
    setNote(null);
    // Text zusätzlich in die Zwischenablage – manche WhatsApp-Versionen übernehmen beim Bild-Teilen keinen Text.
    void copy(p.caption);
    try {
      if (shareable && file) {
        await navigator.share({ files: [file], text: p.caption });
      } else if (navigator.share) {
        await navigator.share({ text: p.caption });
        setNote("Nur Text geteilt – Bild bitte zusätzlich herunterladen und anhängen.");
      } else {
        setNote("Teilen wird von diesem Browser nicht unterstützt. Text wurde kopiert – Bild herunterladen und in WhatsApp einfügen.");
        return;
      }
      setShared(true);
    } catch (e: any) {
      if (e?.name === "AbortError") return; // Nutzer hat abgebrochen
      if (e?.name === "NotAllowedError") {
        setNote("Der Browser hat das Teilen blockiert – bitte noch einmal tippen.");
        return;
      }
      setNote(`Teilen fehlgeschlagen: ${e?.message ?? e}. Text ist kopiert – Bild herunterladen.`);
    }
  };

  const copyText = async () => setNote((await copy(p.caption)) ? "Text kopiert." : "Kopieren nicht möglich – Text unten markieren.");
  const saveImage = async () => {
    const f = file ?? (await loadImage(p));
    if (f) download(f);
    else if (p.media_url) window.open(p.media_url, "_blank", "noopener");
    else setNote("Kein Bild vorhanden.");
  };
  const markPublished = () =>
    act(() => api(`/api/publications/${p.id}/mark-published`, { method: "POST", json: {} }), onDone);

  return (
    <div className={`card wa-item${shared ? " wa-done" : ""}`}>
      {p.media_url ? <img src={p.media_url} alt="" /> : <div />}
      <div className="grid" style={{ gap: 10 }}>
        <div className="row">
          <strong className="grow">{p.deal_title?.slice(0, 80)}</strong>
          <span className="pill">{eur(p.price_cents)}</span>
          {p.dry_run && <span className="pill warn">Testmodus</span>}
        </div>
        <div className="small muted">Erstellt für {dt(p.scheduled_at)}</div>
        <div className="wa-actions">
          <button className="btn primary wa-big" onClick={share} disabled={file === undefined && !!p.media_url}>
            {file === undefined && p.media_url ? "Bild wird geladen …" : shareable ? "Bild + Text teilen" : "Teilen"}
          </button>
          <button className={`btn wa-big${shared ? " primary" : ""}`} onClick={markPublished}>Als veröffentlicht markieren</button>
        </div>
        <div className="wa-actions">
          <button className="btn" onClick={copyText}>Text kopieren</button>
          <button className="btn" onClick={saveImage}>Bild herunterladen</button>
        </div>
        {note && <p className="small" style={{ margin: 0 }}>{note}</p>}
        <details><summary className="small">Text anzeigen</summary><pre>{p.caption}</pre></details>
      </div>
    </div>
  );
}

function DigestBox() {
  const [d, setD] = useState<Digest | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [note, setNote] = useState<string | null>(null);
  const load = async () => {
    setNote(null);
    try {
      setD(await api<Digest>("/api/whatsapp/digest"));
      setErr(null);
    } catch (e: any) {
      setErr(e.message || "Fehler");
    }
  };
  const share = async () => {
    if (!d) return;
    void copy(d.text);
    if (!navigator.share) { setNote("Teilen nicht verfügbar – Text wurde kopiert."); return; }
    try {
      await navigator.share({ text: d.text });
    } catch (e: any) {
      if (e?.name !== "AbortError") setNote("Teilen fehlgeschlagen – Text wurde kopiert.");
    }
  };
  return (
    <div className="card grid" style={{ gap: 10 }}>
      <div className="row">
        <h2 className="grow" style={{ margin: 0 }}>Tages-Zusammenfassung</h2>
        <button className="btn" onClick={load}>{d ? "Neu erzeugen" : "Top 5 erzeugen"}</button>
      </div>
      <p className="small muted" style={{ margin: 0 }}>Sammelnachricht der 5 besten aktiven Deals mit Anzeige-Kennzeichnung,
        Preis-Zeitstempel und Links auf die Deal-Seiten. Preise kurz vor dem Teilen neu erzeugen.</p>
      <ErrorBox error={err} />
      {d && (
        <>
          <div className="small muted">Erzeugt {d.generated_at} · {d.count} Deals</div>
          <pre>{d.text}</pre>
          <div className="wa-actions">
            <button className="btn primary wa-big" onClick={share} disabled={d.count === 0}>Zusammenfassung teilen</button>
            <button className="btn" onClick={async () => setNote((await copy(d.text)) ? "Text kopiert." : "Kopieren nicht möglich.")}>
              Text kopieren
            </button>
          </div>
        </>
      )}
      {note && <p className="small" style={{ margin: 0 }}>{note}</p>}
    </div>
  );
}

export default function WhatsAppVersand() {
  const { data, error, loading, reload } = useApi<Pub[]>(QUEUE);
  const [files, setFiles] = useState<Record<number, File | null>>({});
  const started = useRef<Set<number>>(new Set());

  // Bilder vorab laden, damit navigator.share direkt im Klick (Nutzergeste) aufgerufen werden kann.
  useEffect(() => {
    for (const p of data ?? []) {
      if (!p.media_url || started.current.has(p.id)) continue;
      started.current.add(p.id);
      loadImage(p).then((f) => setFiles((m) => ({ ...m, [p.id]: f })));
    }
  }, [data]);

  return (
    <>
      <div className="topbar">
        <h1 className="grow">WhatsApp-Versand</h1>
        <button className="btn" onClick={reload} disabled={loading}>Aktualisieren</button>
        <Link className="btn" href="/admin/platform/whatsapp">Kanal-Einstellungen</Link>
      </div>
      <div className="card" style={{ marginBottom: 16 }}>
        <ol className="wa-steps small">
          <li>Am Handy diese Seite öffnen und bei einem Beitrag <b>„Bild + Text teilen“</b> tippen.</li>
          <li>Im Teilen-Menü <b>WhatsApp</b> wählen und oben bei „Kanäle“ den DealFehler-Kanal auswählen.</li>
          <li>Text prüfen (beginnt mit „Anzeige“, Preis mit Stand) und senden.</li>
          <li>Zurück hier: <b>„Als veröffentlicht markieren“</b> – dabei wird der Preis nochmals geprüft.</li>
        </ol>
        <p className="small muted" style={{ margin: "8px 0 0" }}>WhatsApp-Kanäle bieten keine offizielle Veröffentlichungs-API für
          Dritte – deshalb kein Bot und keine WhatsApp-Web-Automatisierung, sondern Teilen per Fingertipp.</p>
      </div>
      <DigestBox />
      <h2 style={{ marginTop: 20 }}>Warteschlange {data ? `(${data.length})` : ""}</h2>
      <ErrorBox error={error} />
      <div className="wa-queue">
        {data?.length === 0 && <p className="muted">Keine Beiträge warten auf Freigabe.</p>}
        {data?.map((p) => (
          <QueueItem key={p.id} p={p} file={p.media_url ? files[p.id] : null} onDone={reload} />
        ))}
      </div>
    </>
  );
}
