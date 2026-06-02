import { Pause, Play, RotateCcw, SkipBack, SkipForward } from "lucide-react";
import type { AlgorithmName, Graph } from "../types";
import { algorithmLabels, algorithms } from "../utils/labels";

interface Props {
  graph: Graph | null;
  algorithm: AlgorithmName;
  setAlgorithm: (algorithm: AlgorithmName) => void;
  startNode: string;
  setStartNode: (node: string) => void;
  goalNode: string;
  setGoalNode: (node: string) => void;
  onRun: () => void;
  isLoading: boolean;
  playback: {
    index: number;
    playing: boolean;
    speed: number;
    setSpeed: (speed: number) => void;
    play: () => void;
    pause: () => void;
    reset: () => void;
    next: () => void;
    previous: () => void;
  };
  stepCount: number;
}

export function AlgorithmControls({
  graph,
  algorithm,
  setAlgorithm,
  startNode,
  setStartNode,
  goalNode,
  setGoalNode,
  onRun,
  isLoading,
  playback,
  stepCount,
}: Props) {
  return (
    <section className="space-y-4">
      <div className="grid grid-cols-1 gap-3 sm:grid-cols-3">
        <label className="field">
          <span>Algorithm</span>
          <select value={algorithm} onChange={(event) => setAlgorithm(event.target.value as AlgorithmName)}>
            {algorithms.map((item) => (
              <option key={item} value={item}>
                {algorithmLabels[item]}
              </option>
            ))}
          </select>
        </label>
        <label className="field">
          <span>Start</span>
          <select value={startNode} onChange={(event) => setStartNode(event.target.value)} disabled={!graph}>
            {graph?.nodes.map((node) => <option key={node.id}>{node.id}</option>)}
          </select>
        </label>
        <label className="field">
          <span>Goal</span>
          <select value={goalNode} onChange={(event) => setGoalNode(event.target.value)} disabled={!graph}>
            {graph?.nodes.map((node) => <option key={node.id}>{node.id}</option>)}
          </select>
        </label>
      </div>
      <div className="flex flex-wrap items-center gap-2">
        <button className="primary-button" onClick={onRun} disabled={!graph || isLoading}>
          {isLoading ? "Running" : "Run"}
        </button>
        <button className="icon-button" onClick={playback.previous} disabled={stepCount === 0} title="Previous step">
          <SkipBack size={18} />
        </button>
        <button className="icon-button" onClick={playback.playing ? playback.pause : playback.play} disabled={stepCount === 0} title={playback.playing ? "Pause" : "Play"}>
          {playback.playing ? <Pause size={18} /> : <Play size={18} />}
        </button>
        <button className="icon-button" onClick={playback.next} disabled={stepCount === 0} title="Next step">
          <SkipForward size={18} />
        </button>
        <button className="icon-button" onClick={playback.reset} disabled={stepCount === 0} title="Reset">
          <RotateCcw size={18} />
        </button>
        <label className="ml-auto flex min-w-[210px] items-center gap-3 text-sm text-slate-600">
          Speed
          <input min="120" max="1500" step="50" type="range" value={playback.speed} onChange={(event) => playback.setSpeed(Number(event.target.value))} />
        </label>
        <span className="text-sm font-semibold text-slate-700">
          {stepCount ? playback.index + 1 : 0} / {stepCount}
        </span>
      </div>
    </section>
  );
}
