// frontend/src/components/ui/tabs.tsx
import React from "react";

export function Tabs(props: any) { return <div {...props}/>; }
export function TabsList(props: any) { return <div className="flex space-x-2" {...props}/>; }
export function TabsTrigger(props: any) {
  return <button className = "px-3 py-1 rounded-md border-b-2 border-transparent data-[state=active]:border-primary" {...props}/>;
}
export function TabsContent(props: any) { return <div {...props}/>; }
