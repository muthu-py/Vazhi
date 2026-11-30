import { useQuery, useQueryClient } from "@tanstack/react-query";
import { useEffect, useState } from "react";
import { Route, Routes } from "react-router";

import { fetchHealth } from "@/infrastructure/api/health";
import { createSessionClient } from "@/infrastructure/api/session";
import { createInteraction } from "@/modules/interaction";
import type { Interaction } from "@/modules/interaction";
import { AssistantPage, FoundationPage } from "@/modules/presentation";
import {
  browserSpeechProvider,
  createSpeechController,
} from "@/modules/speech_synthesis";
import type { SpeechController } from "@/modules/speech_synthesis";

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
      <Route path="/technical" element={<FoundationRoute />} />
      <Route path="*" element={<AssistantRoute />} />
    </Routes>
  );
}

function AssistantRoute() {
  const query = useQueryClient();
  const [runtime, setRuntime] = useState<{
    interaction: Interaction;
    speech: SpeechController;
  }>();
  useEffect(() => {
    const speech = createSpeechController(browserSpeechProvider(window));
    const interaction = createInteraction(query, createSessionClient(), speech);
    let active = true;
    queueMicrotask(() => {
      if (active) setRuntime({ interaction, speech });
    });
    return () => {
      active = false;
      interaction.dispose();
      speech.dispose();
    };
  }, [query]);
  return runtime ? (
    <AssistantPage {...runtime} />
  ) : (
    <main aria-busy="true">Vazhi</main>
  );
}
