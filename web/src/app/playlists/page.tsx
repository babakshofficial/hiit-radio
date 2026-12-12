"use client";

import { useCallback, useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { toast } from "sonner";
import {
  ArrowDown,
  ArrowLeft,
  ArrowUp,
  Download,
  Globe,
  Link2,
  Lock,
  Plus,
  Star,
  Trash2,
} from "lucide-react";
import { api } from "@/lib/api";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";

type Playlist = {
  id: number;
  name: string;
  track_count?: number;
  follower_count?: number;
  is_public: boolean;
  share_link?: string | null;
};

type Item = { id: number; title: string; artist?: string | null; album?: string | null };

type Detail = Playlist & { is_owner: boolean; following: boolean; items: Item[] };

type ListResponse = {
  own: Playlist[];
  followed: Playlist[];
  limits: { playlists: number; tracks: number };
};

function errorText(e: unknown) {
  return e instanceof Error ? e.message : "خطا";
}

export default function PlaylistsPage() {
  const router = useRouter();
  const [list, setList] = useState<ListResponse | null>(null);
  const [detail, setDetail] = useState<Detail | null>(null);
  const [newName, setNewName] = useState("");
  const [rename, setRename] = useState("");
  const [busy, setBusy] = useState(false);

  const loadList = useCallback(async () => {
    setList(await api<ListResponse>("/playlists"));
  }, []);

  const open = useCallback(async (id: number) => {
    const d = await api<Detail>(`/playlists/${id}`);
    setDetail(d);
    setRename(d.name);
  }, []);

  useEffect(() => {
    let alive = true;
    api<ListResponse>("/playlists")
      .then((res) => {
        if (alive) setList(res);
      })
      .catch((e) => toast.error(errorText(e)));
    return () => {
      alive = false;
    };
  }, []);

  async function run(action: () => Promise<unknown>, after?: () => Promise<void>) {
    setBusy(true);
    try {
      await action();
      if (after) await after();
    } catch (e) {
      toast.error(errorText(e));
    } finally {
      setBusy(false);
    }
  }

  async function create() {
    const name = newName.trim();
    if (!name) return;
    await run(
      () => api<Playlist>("/playlists", { method: "POST", body: JSON.stringify({ name }) }),
      async () => {
        setNewName("");
        await loadList();
      },
    );
  }

  async function download(item: Item) {
    await run(async () => {
      await api("/jobs/download", {
        method: "POST",
        body: JSON.stringify({ query: [item.title, item.artist].filter(Boolean).join(" ") }),
      });
      toast.success("دانلود شروع شد");
      router.push("/");
    });
  }

  async function copyLink(link: string) {
    try {
      await navigator.clipboard.writeText(link);
      toast.success("لینک کپی شد");
    } catch {
      toast.message(link);
    }
  }

  if (detail) {
    const d = detail;
    const refresh = () => open(d.id);
    return (
      <div className="flex flex-col gap-4">
        <div className="flex items-center gap-2">
          <Button
            size="icon-sm"
            variant="ghost"
            aria-label="بازگشت"
            onClick={() => {
              setDetail(null);
              loadList().catch((e) => toast.error(errorText(e)));
            }}
          >
            <ArrowLeft />
          </Button>
          <h1 className="text-2xl font-semibold">{d.name}</h1>
          <Badge variant="secondary">{d.is_public ? "عمومی" : "خصوصی"}</Badge>
        </div>
        <p className="text-sm text-muted-foreground">
          {d.items.length} آهنگ
          {d.follower_count ? ` · ${d.follower_count} دنبال‌کننده` : ""}
        </p>

        {d.is_owner ? (
          <div className="flex flex-wrap items-center gap-2">
            <Input
              className="w-48"
              value={rename}
              maxLength={64}
              onChange={(e) => setRename(e.target.value)}
            />
            <Button
              size="sm"
              variant="outline"
              disabled={busy || !rename.trim() || rename.trim() === d.name}
              onClick={() =>
                run(
                  () =>
                    api(`/playlists/${d.id}`, {
                      method: "PATCH",
                      body: JSON.stringify({ name: rename.trim() }),
                    }),
                  refresh,
                )
              }
            >
              تغییر نام
            </Button>
            <Button
              size="sm"
              variant="outline"
              disabled={busy}
              onClick={() =>
                run(
                  () =>
                    api(`/playlists/${d.id}`, {
                      method: "PATCH",
                      body: JSON.stringify({ is_public: !d.is_public }),
                    }),
                  refresh,
                )
              }
            >
              {d.is_public ? <Lock /> : <Globe />}
              {d.is_public ? "خصوصی کن" : "عمومی کن"}
            </Button>
            {d.share_link && (
              <Button size="sm" variant="outline" onClick={() => copyLink(d.share_link!)}>
                <Link2 />
                کپی لینک
              </Button>
            )}
            <Button
              size="sm"
              variant="destructive"
              disabled={busy}
              onClick={() => {
                if (!window.confirm(`«${d.name}» حذف شود؟`)) return;
                run(
                  () => api(`/playlists/${d.id}`, { method: "DELETE" }),
                  async () => {
                    setDetail(null);
                    await loadList();
                  },
                );
              }}
            >
              <Trash2 />
              حذف
            </Button>
          </div>
        ) : (
          <div>
            <Button
              size="sm"
              variant={d.following ? "outline" : "default"}
              disabled={busy}
              onClick={() =>
                run(
                  () =>
                    api(`/playlists/${d.id}/follow`, {
                      method: d.following ? "DELETE" : "POST",
                    }),
                  refresh,
                )
              }
            >
              <Star />
              {d.following ? "لغو دنبال‌کردن" : "دنبال کن"}
            </Button>
          </div>
        )}

        {!d.items.length && (
          <p className="text-sm text-muted-foreground">
            هنوز آهنگی ندارد. در ربات، دکمهٔ «➕ پلی‌لیست» زیر هر آهنگ را بزنید.
          </p>
        )}
        {d.items.map((item, i) => (
          <Card key={item.id}>
            <CardContent className="flex items-center justify-between gap-3 py-4">
              <div className="flex items-center gap-3">
                <Badge variant="secondary">{i + 1}</Badge>
                <div>
                  <p className="font-medium">{item.title}</p>
                  <p className="text-sm text-muted-foreground">{item.artist}</p>
                </div>
              </div>
              <div className="flex gap-1">
                <Button
                  size="icon-sm"
                  variant="outline"
                  aria-label="دانلود"
                  disabled={busy}
                  onClick={() => download(item)}
                >
                  <Download />
                </Button>
                {d.is_owner && (
                  <>
                    <Button
                      size="icon-sm"
                      variant="ghost"
                      aria-label="بالا"
                      disabled={busy || i === 0}
                      onClick={() =>
                        run(
                          () =>
                            api(`/playlists/${d.id}/items/${item.id}/move`, {
                              method: "POST",
                              body: JSON.stringify({ direction: "up" }),
                            }),
                          refresh,
                        )
                      }
                    >
                      <ArrowUp />
                    </Button>
                    <Button
                      size="icon-sm"
                      variant="ghost"
                      aria-label="پایین"
                      disabled={busy || i === d.items.length - 1}
                      onClick={() =>
                        run(
                          () =>
                            api(`/playlists/${d.id}/items/${item.id}/move`, {
                              method: "POST",
                              body: JSON.stringify({ direction: "down" }),
                            }),
                          refresh,
                        )
                      }
                    >
                      <ArrowDown />
                    </Button>
                    <Button
                      size="icon-sm"
                      variant="ghost"
                      aria-label="حذف آهنگ"
                      disabled={busy}
                      onClick={() =>
                        run(
                          () =>
                            api(`/playlists/${d.id}/items/${item.id}`, { method: "DELETE" }),
                          refresh,
                        )
                      }
                    >
                      <Trash2 />
                    </Button>
                  </>
                )}
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    );
  }

  if (!list) return <p className="text-muted-foreground">بارگذاری…</p>;

  const card = (p: Playlist, followed: boolean) => (
    <Card
      key={`${followed ? "f" : "o"}-${p.id}`}
      className="cursor-pointer"
      onClick={() => open(p.id).catch((e) => toast.error(errorText(e)))}
    >
      <CardContent className="flex items-center justify-between gap-3 py-4">
        <div>
          <p className="font-medium">
            {followed ? "⭐ " : ""}
            {p.name}
          </p>
          <p className="text-sm text-muted-foreground">{p.track_count ?? 0} آهنگ</p>
        </div>
        {p.is_public && <Badge variant="outline">عمومی</Badge>}
      </CardContent>
    </Card>
  );

  return (
    <div className="flex flex-col gap-4">
      <h1 className="text-2xl font-semibold">پلی‌لیست‌ها</h1>
      <div className="flex gap-2">
        <Input
          placeholder="نام پلی‌لیست جدید"
          value={newName}
          maxLength={64}
          onChange={(e) => setNewName(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") create();
          }}
        />
        <Button disabled={busy || !newName.trim()} onClick={create}>
          <Plus />
          ساختن
        </Button>
      </div>
      <p className="text-xs text-muted-foreground">
        {list.own.length}/{list.limits.playlists} پلی‌لیست · تا {list.limits.tracks} آهنگ در هر کدام
      </p>
      {list.own.map((p) => card(p, false))}
      {!!list.followed.length && (
        <>
          <h2 className="mt-2 text-lg font-medium">دنبال‌شده‌ها</h2>
          {list.followed.map((p) => card(p, true))}
        </>
      )}
      {!list.own.length && !list.followed.length && (
        <p className="text-sm text-muted-foreground">
          هنوز پلی‌لیستی ندارید. یکی بسازید و در ربات با دکمهٔ «➕ پلی‌لیست» آهنگ اضافه کنید.
        </p>
      )}
    </div>
  );
}
