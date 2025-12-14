
# UserSync

Serializer for syncing user profile data from the mobile app.  This is used when the mobile app wants to update the user\'s profile after Firebase authentication.

## Properties

Name | Type
------------ | -------------
`firstName` | string
`lastName` | string
`phoneNumber` | string
`preferredLanguage` | string

## Example

```typescript
import type { UserSync } from ''

// TODO: Update the object below with actual values
const example = {
  "firstName": null,
  "lastName": null,
  "phoneNumber": null,
  "preferredLanguage": null,
} satisfies UserSync

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as UserSync
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


