// Call a CampusAI API endpoint and normalize errors.
export async function api(path, options = {}) {
  const isFormData = options.body instanceof FormData;
  const headers = isFormData
    ? options.headers || {}
    : { 'Content-Type': 'application/json', ...(options.headers || {}) };
  const response = await fetch(`/api${path}`, { ...options, headers });
  const isJson = (response.headers.get('content-type') || '').includes('json');
  const payload = isJson ? await response.json() : response;

  if (!response.ok) {
    throw Error(payload.error || 'Something went wrong.');
  }

  return payload;
}
