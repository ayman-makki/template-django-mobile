
# PatchedUserCurrent

Serializer for the current user\'s profile.

## Properties

Name | Type
------------ | -------------
`id` | number
`email` | string
`username` | string
`firstName` | string
`lastName` | string
`phoneNumber` | string
`role` | [RoleEnum](RoleEnum.md)
`status` | [UserCurrentStatusEnum](UserCurrentStatusEnum.md)
`preferredLanguage` | string
`firebaseUid` | string
`createdAt` | Date
`modifiedAt` | Date

## Example

```typescript
import type { PatchedUserCurrent } from ''

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "email": null,
  "username": null,
  "firstName": null,
  "lastName": null,
  "phoneNumber": null,
  "role": null,
  "status": null,
  "preferredLanguage": null,
  "firebaseUid": null,
  "createdAt": null,
  "modifiedAt": null,
} satisfies PatchedUserCurrent

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as PatchedUserCurrent
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


