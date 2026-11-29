import type { Metadata } from "next";
import Link from "next/link";
import type { PublicDeal } from "@/components/DealCard";
import { serverGet } from "@/lib/api";
import { eur } from "@/lib/format";
import "../../links.css";

export const revalidate = 60;

export const metadata: Metadata = {
  title: "Links & aktuelle Deals",
  description: "Die aktuellsten geprüften Deals von DealFehler – plus WhatsApp-Kanal und Telegram.",
  alternates: { canonical: "/links" },
};

// Quelle für die Klickzuordnung (muss zu ALLOWED_CHANNELS im Backend passen)
const SOURCES = new Set(["instagram", "pinterest", "whatsapp", "telegram", "website", "newsletter"]);
const MAX_DEALS = 12;

type Links = { whatsapp_channel_url: string | null; telegram_channel_url: string | null };
type Props = { searchParams: Promise<{ src?: string }> };

export default async function LinkHub({ searchParams }: Props) {
  const sp = await searchParams;
  const src = sp.src && SOURCES.has(sp.src) ? sp.src : "instagram";
  const [data, links] = await Promise.all([
    serverGet<{ total: number; items: PublicDeal[] }>("/api/public/deals"),
    serverGet<Links>("/api/public/links", 300),
  ]);
  const deals = (data?.items ?? []).filter((d) => d.active).slice(0, MAX_DEALS);

  return (
    <div className="linkhub">
      <header className="linkhub-head">
        <div className="linkhub-badge" aria-hidden="true"><span>DEAL</span><span>FEHLER</span></div>
        <div className="logo">DEAL<span>FEHLER</span></div>
        <p className="linkhub-slogan">Gute Deals. <b>Schlechte Preise.</b> Dein Vorteil.</p>
        <p className="linkhub-ad">
          <strong>Anzeige</strong> Alle Deal-Links sind Affiliate-Links. Als Amazon-Partner verdiene ich an qualifizierten
          Verkäufen – für dich ohne Mehrkosten.
        </p>
      </header>

      {(links?.whatsapp_channel_url || links?.telegram_channel_url) && (
        <nav className="linkhub-channels" aria-label="Kanäle">
          {links.whatsapp_channel_url && (
            <a className="linkhub-channel" href={links.whatsapp_channel_url} target="_blank" rel="noopener">
              WhatsApp-Kanal folgen
            </a>
          )}
          {links.telegram_channel_url && (
            <a className="linkhub-channel alt" href={links.telegram_channel_url} target="_blank" rel="noopener">
              Telegram-Kanal öffnen
            </a>
          )}
        </nav>
      )}

      <h2 className="linkhub-section">Aktuelle Deals</h2>
      {!data ? (
        <p className="error">Deals konnten gerade nicht geladen werden.</p>
      ) : deals.length === 0 ? (
        <p className="muted">Aktuell keine aktiven Deals. Schau bald wieder vorbei.</p>
      ) : (
        <div className="linkhub-deals">
          {deals.map((d) => (
            <Link key={d.slug} href={`/deals/${d.slug}?src=${src}`} className="linkhub-deal">
              {d.image_url ? <img src={d.image_url} alt="" loading="lazy" /> : <div className="ph">%</div>}
              <div className="body">
                <div><span className={`pill ${d.label.startsWith("Preisfehler") ? "neon" : ""}`}>{d.label}</span></div>
                <span className="t">{d.title}</span>
                <span className="p">{eur(d.price_cents)}</span>
                {d.price_stand && <span className="muted small">Preis Stand: {d.price_stand}</span>}
                <span className="go">Zum Deal →</span>
              </div>
            </Link>
          ))}
        </div>
      )}

      <div className="linkhub-more">
        <Link className="btn" href="/">Alle Deals ansehen</Link>
      </div>
      <p className="disclosure">
        Preise und Verfügbarkeit können sich jederzeit ändern; maßgeblich ist der Preis beim Händler zum Kaufzeitpunkt.
        „Preisfehler-Verdacht“ bedeutet einen ungewöhnlich niedrigen Preis – ob der Händler liefert, ist offen.
      </p>
      <div className="linkhub-legal">
        <Link href="/impressum">Impressum</Link>
        <Link href="/datenschutz">Datenschutz</Link>
      </div>
    </div>
  );
}
