
# UserCurrentError

Error serializer for user profile operations.

## Properties

Name | Type
------------ | -------------
`firstName` | Array&lt;string&gt;
`lastName` | Array&lt;string&gt;
`phoneNumber` | Array&lt;string&gt;
`preferredLanguage` | Array&lt;string&gt;

## Example

```typescript
import type { UserCurrentError } from ''

// TODO: Update the object below with actual values
const example = {
  "firstName": null,
  "lastName": null,
  "phoneNumber": null,
  "preferredLanguage": null,
} satisfies UserCurrentError

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as UserCurrentError
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


