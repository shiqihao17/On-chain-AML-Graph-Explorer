"use client";

import { useRouter } from "next/navigation";
import { FormEvent, useState } from "react";

const demoAddresses = ["addr_001", "addr_006", "addr_012", "addr_021", "addr_034"];

export default function SearchBar() {
  const router = useRouter();
  const [addressId, setAddressId] = useState("addr_006");

  function goToAddress(id: string) {
    const trimmed = id.trim();
    if (trimmed) {
      router.push(`/address/${encodeURIComponent(trimmed)}`);
    }
  }

  function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    goToAddress(addressId);
  }

  return (
    <div className="space-y-4">
      <form onSubmit={onSubmit} className="flex flex-col gap-3 sm:flex-row">
        <input
          value={addressId}
          onChange={(event) => setAddressId(event.target.value)}
          placeholder="Enter address_id, e.g. addr_006"
          className="h-12 flex-1 rounded-md border border-line bg-white px-4 text-sm outline-none transition focus:border-riskBlue focus:ring-2 focus:ring-blue-100"
        />
        <button className="h-12 rounded-md bg-ink px-6 text-sm font-semibold text-white transition hover:bg-slate-700">
          Search
        </button>
      </form>
      <div className="flex flex-wrap gap-2">
        {demoAddresses.map((id) => (
          <button
            key={id}
            type="button"
            onClick={() => goToAddress(id)}
            className="rounded-md border border-line bg-white px-3 py-2 text-sm font-medium text-ink transition hover:border-riskBlue hover:text-riskBlue"
          >
            {id}
          </button>
        ))}
      </div>
    </div>
  );
}
