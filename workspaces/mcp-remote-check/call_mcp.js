#!/usr/bin/env node
"use strict";

const DEFAULT_HOST_PREFIX = "scratch-mcp-worker";
const DEFAULT_HOST_MID = "api-connector";
const DEFAULT_HOST_SUFFIX = "workers";
const DEFAULT_HOST_TLD = "dev";
const DEFAULT_ENDPOINT_PATH = "/mcp";

function assembleEndpointUrl(options = {}) {
  const endpointPath = options.path || process.env.TARGET_PATH || DEFAULT_ENDPOINT_PATH;
  const hostPrefix = (
    options.prefix ||
    process.env.TARGET_PREFIX ||
    DEFAULT_HOST_PREFIX
  ).trim();
  const hostMid = (
    options.mid !== undefined
      ? options.mid
      : process.env.TARGET_MID !== undefined
        ? process.env.TARGET_MID
        : DEFAULT_HOST_MID
  ).trim();
  const hostSuffix = (
    options.suffix ||
    process.env.TARGET_SUFFIX ||
    DEFAULT_HOST_SUFFIX
  ).trim();
  const hostTld = (
    options.tld ||
    process.env.TARGET_TLD ||
    DEFAULT_HOST_TLD
  ).trim();

  const labels = [hostPrefix];
  if (hostMid) {
    labels.push(hostMid);
  }
  labels.push(hostSuffix, hostTld);

  const normalizedPath = endpointPath.startsWith("/") ? endpointPath : `/${endpointPath}`;
  return `https://${labels.join(".")}${normalizedPath}`;
}

function parseCliFlags(argv) {
  const parsed = {};
  for (let i = 0; i < argv.length; i += 1) {
    const item = argv[i];
    if (!item.startsWith("--")) {
      continue;
    }
    const key = item.slice(2);
    const val = argv[i + 1];
    if (val !== undefined && !val.startsWith("--")) {
      parsed[key] = val;
      i += 1;
    } else {
      parsed[key] = "true";
    }
  }
  return parsed;
}

async function runRequest(opts = {}) {
  const target = assembleEndpointUrl(opts);
  const httpMethod = (opts.method || process.env.TARGET_METHOD || "POST").toUpperCase();
  const rpcMethod = opts.rpcMethod || process.env.RPC_METHOD || "tools/list";
  const rpcId = opts.id !== undefined ? Number(opts.id) : 2;

  const requestInit = {
    method: httpMethod,
    headers: {},
  };

  if (httpMethod === "POST") {
    requestInit.headers["Content-Type"] = "application/json";
    requestInit.body = JSON.stringify({
      jsonrpc: "2.0",
      id: Number.isNaN(rpcId) ? 2 : rpcId,
      method: rpcMethod,
      params: {},
    });
  }

  const res = await fetch(target, requestInit);
  const body = await res.text();
  return {
    target,
    status: res.status,
    body,
  };
}

async function main() {
  const flags = parseCliFlags(process.argv.slice(2));
  const outcome = await runRequest({
    prefix: flags.prefix,
    mid: flags.mid,
    suffix: flags.suffix,
    tld: flags.tld,
    path: flags.path,
    method: flags.method,
    rpcMethod: flags["rpc-method"],
    id: flags.id,
  });

  console.log(
    JSON.stringify(
      {
        url: outcome.target,
        status: outcome.status,
        body: outcome.body,
      },
      null,
      2,
    ),
  );

  if (outcome.status < 200 || outcome.status >= 300) {
    process.exitCode = 1;
  }
}

if (require.main === module) {
  main().catch((err) => {
    console.error(
      JSON.stringify(
        {
          error: err && err.message ? err.message : String(err),
        },
        null,
        2,
      ),
    );
    process.exitCode = 1;
  });
}

module.exports = {
  assembleEndpointUrl,
  parseCliFlags,
  runRequest,
};
