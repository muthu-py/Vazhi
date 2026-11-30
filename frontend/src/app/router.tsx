import { useQuery, useQueryClient } from "@tanstack/react-query";
import { useEffect, useState } from "react";
import {
  Navigate,
  Outlet,
  Route,
  Routes,
  useOutletContext,
} from "react-router";

import { fetchHealth } from "@/infrastructure/api/health";
import { createSessionClient } from "@/infrastructure/api/session";
import { createInteraction } from "@/modules/interaction";
import type { Interaction } from "@/modules/interaction";
import {
  FoundationPage,
  ProductPage,
  PictureInPicture,
  productRoutes,
} from "@/modules/presentation";
import {
  browserSpeechProvider,
  createSpeechController,
  localSpeechFallback,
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
      <Route element={<ProductRuntime />}>
        {Object.entries(productRoutes).map(([path, page]) => (
          <Route
            key={path}
            path={path}
            element={<ProductRoute page={page} />}
          />
        ))}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Route>
    </Routes>
  );
}

type Runtime = { interaction: Interaction; speech: SpeechController };
type ProductContext = Runtime & {
  lastReply: string;
  onReply: (reply: string) => void;
};

function ProductRoute({
  page,
}: {
  page: (typeof productRoutes)[keyof typeof productRoutes];
}) {
  const runtime = useOutletContext<ProductContext>();
  return <ProductPage key={page} page={page} {...runtime} />;
}

function ProductRuntime() {
  const query = useQueryClient();
  const [runtime, setRuntime] = useState<Runtime>();
  const [lastReply, setLastReply] = useState("");
  useEffect(() => {
    const speech = createSpeechController(
      browserSpeechProvider(window),
      localSpeechFallback(() => new window.Audio()),
    );
    const interaction = createInteraction(query, createSessionClient(), speech);
    const unwatch = interaction.subscribe(() => {
      if (!interaction.getSnapshot().session) setLastReply("");
    });
    let active = true;
    queueMicrotask(() => {
      if (active) setRuntime({ interaction, speech });
    });
    return () => {
      active = false;
      unwatch();
      interaction.dispose();
      speech.dispose();
    };
  }, [query]);
  return runtime ? (
    <PictureInPicture interaction={runtime.interaction}>
      <Outlet context={{ ...runtime, lastReply, onReply: setLastReply }} />
    </PictureInPicture>
  ) : (
    <main aria-busy="true">Vazhi</main>
  );
}
