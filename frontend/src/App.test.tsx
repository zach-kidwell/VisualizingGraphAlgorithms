import "@testing-library/jest-dom/vitest";
import { render, screen } from "@testing-library/react";
import { beforeEach, expect, test, vi } from "vitest";
import App from "./App";

vi.mock("./components/GraphCanvas", () => ({
  GraphCanvas: () => <div data-testid="graph-canvas" />,
}));

beforeEach(() => {
  vi.stubGlobal(
    "fetch",
    vi.fn(async () => ({
      ok: true,
      status: 200,
      json: async () => ({
        nodes: [
          { id: "A", x: 0, y: 0 },
          { id: "B", x: 100, y: 0 },
        ],
        edges: [{ id: "AB", source: "A", target: "B", weight: 1, directed: false }],
        directed: false,
        weighted: false,
        graph_type: "random",
      }),
      text: async () => "",
    }))
  );
});

test("renders the application title", () => {
  render(<App />);
  expect(screen.getByText("Visualizing Graph Algorithms")).toBeInTheDocument();
});
