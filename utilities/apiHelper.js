import Ajv from 'ajv';
const ajv = new Ajv({ allErrors: true });

// Validate a JSON body against a JSON schema. Returns the list of errors (empty list = valid).
export function validateSchema(schema, body) {
  const validate = ajv.compile(schema);
  return validate(body) ? [] : validate.errors;
}

// Send a request and measure how long it took (ms)
export async function timedRequest(requestFn) {
  const start = Date.now();
  const response = await requestFn();
  return { response, time: Date.now() - start };
}
