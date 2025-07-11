// frontend/src/App.tsx
import { useEffect, useState } from "react";
import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Moon, Sun } from "lucide-react";

const API = "http://localhost:8000/records/";

export default function App() {
  const [records, setRecords] = useState<any[]>([]);
  const [tab, setTab] = useState("Amazon");
  const [theme, setTheme] = useState<"light" | "dark">(() => {
    return (localStorage.getItem("theme") as "light" | "dark") || "light";
  });

  useEffect(() => {
    fetch(API).then(r=>r.json()).then(setRecords).catch(console.error);
  }, []);

  // toggle the `dark` class on the html element so Tailwind dark mode works
  useEffect(() => {
    document.documentElement.classList.toggle("dark", theme === "dark");
    localStorage.setItem("theme", theme);
  }, [theme]);

  const handle = (id:number, status:string) => {
    fetch(`${API}${id}/status?status=${status}&decision_by=frontend`, { method: "PUT" })
      .then(r=>r.json()).then(updated=>{
        setRecords(prev=>prev.map(r=>r.id===updated.id?updated:r));
      });
  };

  const filtered = records.filter(r=>r.source===tab);
  return (
    <div
      className="font-geek min-h-screen bg-white text-black dark:bg-zinc-900 dark:text-white transition-colors"
    >
      <header
        className="flex justify-end items-center p-4 border-b shadow bg-primary dark:bg-gray-800 text-white"
      >
        <Button
          variant="ghost"
          onClick={() => setTheme((t) => (t === "light" ? "dark" : "light"))}
        >
          {theme === "light" ? <Moon size={18} /> : <Sun size={18} />}
        </Button>
      </header>

      <Tabs value={tab} onValueChange={setTab} className="p-6">
        <TabsList>
          <TabsTrigger value="Amazon">Amazon</TabsTrigger>
          <TabsTrigger value="Dell">Dell</TabsTrigger>
          <TabsTrigger value="Verizon">Verizon</TabsTrigger>
        </TabsList>
        <TabsContent value={tab} className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
          {filtered.map(r=>(
            <Card key={r.id} className="rounded-xl shadow hover:shadow-lg transition">
              <CardContent className="p-4">
                <div className="font-semibold">{r.item_name}</div>
                <div className="text-xs text-gray-600">{r.model} | SN: {r.serial_number}</div>
                <div className="text-xs text-gray-600">Order: {r.order_number}</div>
                <div className="text-xs text-gray-600">Purchased: {r.date_purchased}</div>
                <div className="text-xs text-gray-600">Delivery: {r.delivery_date}</div>
                <div className="mt-2 text-sm">Status: <strong>{r.status}</strong></div>
                {r.status==="PENDING" && (
                  <div className="mt-3 flex gap-2">
                    <Button size="sm" onClick={()=>handle(r.id,"APPROVED")}>Approve</Button>
                    <Button size="sm" variant="destructive" onClick={()=>handle(r.id,"DENIED")}>Deny</Button>
                  </div>
                )}
              </CardContent>
            </Card>
          ))}
        </TabsContent>
      </Tabs>
    </div>
  );
}
