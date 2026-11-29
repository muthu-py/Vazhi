import { useQuery } from "@tanstack/react-query";
import { Route, Routes } from "react-router";

import { fetchHealth } from "@/infrastructure/api/health";
import { FoundationPage } from "@/modules/presentation";

function FoundationRoute() {
  const health = useQuery({
    queryKey: ["technical", "health"],
    queryFn: ({ signal }) => fetchHealth(signal),
    retry: false,
  });

  let backendStatus = "Checking connection…";
  if (!health.isFetching) {
    backendStatus = health.isSuccess ? "Connected" : "Unavailable";
  }

  return (
    <FoundationPage
      backendStatus={backendStatus}
      isChecking={health.isFetching}
      onCheck={() => void health.refetch()}
    />
  );
}

export function AppRoutes() {
  return (
    <Routes>
      <Route path="*" element={<FoundationRoute />} />
    </Routes>
  );
}
