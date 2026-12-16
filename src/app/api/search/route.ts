import { source } from '@/lib/source';
import { createFromSource } from 'fumadocs-core/search/server';

const docsSearch = createFromSource(source);

/**
 * Search endpoint for the knowledge base (`/docs`).
 */
export async function GET(request: Request) {
  const url = new URL(request.url);
  const query = url.searchParams.get('query');
  if (!query) return Response.json([]);

  const limitParam = url.searchParams.get('limit');
  const limit =
    limitParam !== null && Number.isInteger(Number(limitParam)) ? Number(limitParam) : undefined;
  const options = {
    tag: url.searchParams.get('tag')?.split(','),
    locale: url.searchParams.get('locale'),
    limit,
    mode: url.searchParams.get('mode') === 'vector' ? ('vector' as const) : ('full' as const),
  };

  const docs = await docsSearch.search(query, options);
  return Response.json(limit ? docs.slice(0, limit) : docs);
}
