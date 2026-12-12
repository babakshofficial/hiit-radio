"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { toast } from "sonner";
import { api } from "@/lib/api";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";

type Item = {
  rank?: number;
  title?: string;
  artist?: string;
  cnt?: number;
  movement?: "up" | "down" | "same" | "new" | null;
  delta?: number;
  peak?: number | null;
  weeks?: number | null;
};

function Movement({ item }: { item: Item }) {
  switch (item.movement) {
    case "up":
      return <span className="text-xs font-medium text-emerald-600">▲{item.delta}</span>;
    case "down":
      return <span className="text-xs font-medium text-red-600">▼{item.delta}</span>;
    case "same":
      return <span className="text-xs text-muted-foreground">•</span>;
    case "new":
      return <Badge variant="outline">جدید</Badge>;
    default:
      return null;
  }
}

export default function ChartsPage() {
  const router = useRouter();
  const [period, setPeriod] = useState("week");
  const [kind, setKind] = useState<"songs" | "artists">("songs");
  const [items, setItems] = useState<Item[]>([]);

  useEffect(() => {
    (async () => {
      try {
        const res = await api<{ items: Item[] }>(
          `/top?period=${period}&kind=${kind}&limit=30`,
        );
        setItems(res.items || []);
      } catch (e) {
        toast.error(e instanceof Error ? e.message : "خطا");
      }
    })();
  }, [period, kind]);

  async function download(item: Item) {
    try {
      await api("/jobs/download", {
        method: "POST",
        body: JSON.stringify({
          query: [item.title, item.artist].filter(Boolean).join(" "),
        }),
      });
      toast.success("دانلود شروع شد");
      router.push("/");
    } catch (e) {
      toast.error(e instanceof Error ? e.message : "خطا");
    }
  }

  return (
    <div className="flex flex-col gap-4">
      <h1 className="text-2xl font-semibold">چارت</h1>
      <Tabs value={kind} onValueChange={(v) => setKind(v as "songs" | "artists")}>
        <TabsList>
          <TabsTrigger value="songs">آهنگ‌ها</TabsTrigger>
          <TabsTrigger value="artists">خوانندگان</TabsTrigger>
        </TabsList>
      </Tabs>
      <Tabs value={period} onValueChange={setPeriod}>
        <TabsList>
          <TabsTrigger value="day">روز</TabsTrigger>
          <TabsTrigger value="week">هفته</TabsTrigger>
          <TabsTrigger value="all">همه</TabsTrigger>
        </TabsList>
        <TabsContent value={period} className="mt-4 flex flex-col gap-2">
          {items.map((item, i) => (
            <Card key={`${item.title ?? ""}-${item.artist ?? ""}-${i}`}>
              <CardContent className="flex items-center justify-between gap-3 py-4">
                <div className="flex items-center gap-3">
                  <div className="flex w-10 flex-col items-center gap-1">
                    <Badge variant="secondary">{item.rank ?? i + 1}</Badge>
                    <Movement item={item} />
                  </div>
                  <div>
                    <p className="font-medium">
                      {kind === "artists" ? item.artist : item.title}
                    </p>
                    <p className="text-sm text-muted-foreground">
                      {kind === "artists" ? "" : `${item.artist} · `}
                      {item.cnt} دانلود
                      {item.weeks && item.weeks > 1
                        ? ` · بهترین رتبه #${item.peak} · ${item.weeks} هفته`
                        : ""}
                    </p>
                  </div>
                </div>
                {kind === "songs" && (
                  <Button size="sm" onClick={() => download(item)}>
                    دانلود
                  </Button>
                )}
              </CardContent>
            </Card>
          ))}
          {!items.length && (
            <p className="text-sm text-muted-foreground">داده‌ای نیست</p>
          )}
        </TabsContent>
      </Tabs>
    </div>
  );
}
