import React from "react";
import { plan } from "./timing";
import { Cover } from "./scenes/Cover";
import { Failure } from "./scenes/Failure";
import { Statement } from "./scenes/Statement";
import { Cards } from "./scenes/Cards";
import { Table } from "./scenes/Table";
import { Chain } from "./scenes/Chain";
import { Props } from "./scenes/Props";
import { Exercise } from "./scenes/Exercise";
import { Btb, Takeaways } from "./scenes/Listing";
import { Code } from "./scenes/Code";
import { Traces } from "./scenes/Traces";
import { StateDiagram } from "./scenes/StateDiagram";


export const SlideScene: React.FC<{ lesson: any; s: any }> = ({ lesson, s }) => {
  const p = plan(s);
  switch (s.kind) {
    case "cover": return <Cover lesson={lesson} />;
    case "failure": return <Failure s={s} p={p} />;
    case "statement": return <Statement s={s} p={p} />;
    case "cards": return <Cards s={s} p={p} />;
    case "table": return <Table s={s} p={p} />;
    case "chain": return <Chain s={s} p={p} />;
    case "props": return <Props s={s} p={p} />;
    case "exercise": return <Exercise s={s} p={p} />;
    case "takeaways": return <Takeaways s={s} p={p} />;
    case "btb": return <Btb s={s} p={p} />;
    case "code": return <Code s={s} p={p} />;
    case "traces": return <Traces s={s} p={p} />;
    case "statediagram": return <StateDiagram s={s} />;
    default: return null;
  }
};

